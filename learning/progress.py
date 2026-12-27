"""Shows how several runs are doing while they train side by side (python ppo.py --runs 3).

Every run is a process of its own. With the hidden option --report it prints its news in a form this file can read.
In a terminal the news goes into a table that is updated in place. Otherwise it is printed line by line.
"""
import ctypes
import json
import math
import os
import queue
import subprocess
import sys
import textwrap
import threading
import time

# Marks a line of news. Everything else a run prints was not planned, such as an error, and is shown as it is.
MARK = "@news "
REFRESH_SECONDS = 0.2
# Time to quit after the second Ctrl+C, before a run is ended from here
QUIT_SECONDS = 3
# States after which nothing more happens
OVER = ("saved", "stopped, saved", "quit", "failed", "not started")
# How a run is doing takes this much room, so that the columns stay in place when it changes
STATE_WIDTH = 18
SMALLEST_BAR, LARGEST_BAR = 8, 30
# Left out one by one when the terminal is too narrow, the first one first
LESS_IMPORTANT = ("entropy", "steps/s", "reward", "round", "test", "wins")
LEGEND = "wins: latest 100 training games   test: new levels, now and then   best: best test so far"

# What a run uses to print its news: text for people, and the numbers in it for the table
def say(text=None, **numbers):
    if text:
        print(text, flush=True)

# The same for a run whose news is read by RunsProgress
def report(text=None, **numbers):
    print(MARK + json.dumps({"text": text, **numbers}), flush=True)

def duration(seconds):
    minutes, seconds = divmod(int(seconds), 60)
    hours, minutes = divmod(minutes, 60)
    if hours:
        return f"{hours}h {minutes:02}m"
    return f"{minutes}m {seconds:02}s" if minutes else f"{seconds}s"

# A dash for what is not known yet
def show(number, form):
    return "-" if number is None or math.isnan(number) else format(number, form)

# Windows only follows the codes that move the cursor when asked to. Returns whether they work.
def turn_on_cursor_codes():
    if not sys.stdout.isatty():
        return False
    if os.name != "nt":
        return os.environ.get("TERM") != "dumb"
    kernel = ctypes.windll.kernel32
    kernel.GetStdHandle.restype = ctypes.c_void_p
    output, mode = ctypes.c_void_p(kernel.GetStdHandle(-11)), ctypes.c_ulong()
    return bool(kernel.GetConsoleMode(output, ctypes.byref(mode)) and kernel.SetConsoleMode(output, mode.value | 4))

class Run:
    """What is known about one run."""
    def __init__(self):
        self.name = "new run"
        self.state = "waiting"
        self.process = None
        # The latest news. A key is missing until the run has reported it.
        self.news = {}
        # When its last round should be over
        self.ends = None
        # Lines it printed that are not news, such as an error
        self.messages = []
    
    @property
    def over(self):
        return self.state in OVER
    
    @property
    def progress(self):
        return self.news.get("round", 0) / self.news.get("rounds", 1)
    
    def add_news(self, news):
        self.news |= news
        self.name = self.news.get("name", self.name)
        self.state = self.news.get("state", self.state)
        if "speed" in news:
            self.ends = time.monotonic() + (self.news["rounds"] - news["round"]) * self.news["round_size"] / news["speed"]
    
    def describe_state(self, stopping):
        if self.state != "playing":
            return self.state
        if stopping:
            return "finishing round"
        return f"{duration(max(self.ends - time.monotonic(), 0))} left" if self.ends else "first round"

class RunsProgress:
    """Starts several runs, and shows how they are doing until all of them are over."""
    def __init__(self, number):
        self.runs = [Run() for _ in range(number)]
        # Threads fill this and never wait for the screen, so a run is never held up by a pipe that is full
        self.incoming = queue.SimpleQueue()
        self.start = time.monotonic()
        self.presses = 0
        self.quit_time = None
        # Characters that can't be shown must not end the training
        sys.stdout.reconfigure(errors="replace")
        self.in_place = turn_on_cursor_codes()
        self.drawn, self.drawn_size = [], None
        try:
            "█░".encode(sys.stdout.encoding)
            self.bar_characters = "█░"
        except UnicodeEncodeError:
            self.bar_characters = "#-"
    
    # Ctrl+C also reaches every run by itself, so this only has to remember it
    def press_stop(self, signal_number, frame):
        self.presses += 1
        if self.presses == 2:
            self.quit_time = time.monotonic()
    
    def train(self, command):
        if self.in_place:
            print("\x1b[?25l", end="")      # Hides the cursor
        try:
            for run in self.runs:
                if not self.presses:
                    self.start_run(run, command)
                # A run says its name once it has claimed its number, so wait for that before starting the next one
                while run.state == "starting":
                    self.wait()
                if run.state == "waiting":
                    run.state = "not started"
            while not all(run.over for run in self.runs):
                self.wait()
            self.draw()
        finally:
            if self.in_place:
                print("\x1b[?25h", end="", flush=True)
    
    def start_run(self, run, command):
        run.state = "starting"
        run.process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                                       encoding="utf-8", errors="replace", env={**os.environ, "PYTHONIOENCODING": "utf-8"})
        threading.Thread(target=self.listen, args=(run,), daemon=True).start()
    
    def listen(self, run):
        for line in run.process.stdout:
            self.incoming.put((run, line.rstrip()))
        self.incoming.put((run, None))
    
    # Handles the news since last time
    def wait(self):
        self.draw()
        time.sleep(REFRESH_SECONDS)
        while not self.incoming.empty():
            run, line = self.incoming.get()
            if line is None:
                self.end_run(run)
                continue
            message, mark, news = line.partition(MARK)
            # The same warning can come back after every test
            if message and message not in run.messages[-1:]:
                run.messages.append(message)
                self.print_lines(run, message)
            if mark:
                run.add_news(json.loads(news))
                self.print_lines(run, run.news["text"])
        
        if self.quit_time and time.monotonic() > self.quit_time + QUIT_SECONDS:
            for run in self.runs:
                if run.process and not run.over:
                    run.process.kill()
    
    def end_run(self, run):
        code = run.process.wait()
        if run.over:
            return
        # The first Ctrl+C also ends a run that is still starting, because it has nothing to save yet
        interrupted = run.messages and run.messages[-1].startswith("KeyboardInterrupt")
        if self.presses > 1 or self.presses and (interrupted or run.state == "starting"):
            run.state = "quit"
        else:
            run.state = "failed"
            # An error in Python ends with code 1 and says what went wrong, but a crash or being killed doesn't
            if code != 1 or not run.messages:
                run.messages.append(f"It ended with exit code {code}")
                self.print_lines(run, run.messages[-1])
    
    # Without a table, every line starts with the name of its run
    def print_lines(self, run, text):
        if self.in_place or not text:
            return
        for line in text.splitlines():
            if line.strip():
                print(line if line.startswith(run.name) else f"{run.name}  {line}", flush=True)
    
    def draw(self):
        if not self.in_place:
            return
        try:
            size = os.get_terminal_size(sys.stdout.fileno())
        except OSError:
            size = os.terminal_size((0, 0))
        width, height = size.columns or 80, size.lines or 24
        # Lines that reach the edge or don't fit on the screen would make it scroll
        lines = [line[:width - 1].rstrip() for line in self.lines(width - 1)][:height - 1]
        if size == self.drawn_size:
            if lines == self.drawn:
                return
            back = f"\x1b[{len(self.drawn)}A\r"
        else:
            # Another size moves the old lines around, so start on an empty screen
            back = "\x1b[H\x1b[J" if self.drawn_size else ""
        # Written over the old lines in one go, without clearing them first, so it doesn't flicker
        sys.stdout.write(back + "".join(f"{line}\x1b[K\n" for line in lines) + "\x1b[J")
        sys.stdout.flush()
        self.drawn, self.drawn_size = lines, size
    
    def lines(self, width):
        passed = duration(time.monotonic() - self.start)
        if all(run.over for run in self.runs):
            title = f"Trained {len(self.runs)} runs side by side in {passed}."
        elif self.presses > 1:
            title = "Quitting without saving."
        elif self.presses:
            title = "Stopping: every run finishes its round, tests and saves. Ctrl+C again quits without saving."
        else:
            title = f"Training {len(self.runs)} runs side by side for {passed}. Ctrl+C stops and saves."
        
        lines = [*textwrap.wrap(title, width), "", *self.table(width), "", *textwrap.wrap(LEGEND, width)]
        for run in self.runs:
            if run.messages and (run.state == "failed" or not self.presses):
                lines.append(f"{run.name}: {run.messages[-1]}")
        return lines
    
    def table(self, width):
        rows = [self.row(run) for run in self.runs] + [self.total_row()]
        columns = ["name", "round", "wins", "reward", "entropy", "test", "best", "steps/s", "state"]
        less_important = list(LESS_IMPORTANT)
        while True:
            widths = {column: max(len(column), *(len(row[column]) for row in rows)) for column in columns}
            widths["state"] = max(widths["state"], STATE_WIDTH)
            # Two spaces between columns. The bar is followed by a space and a percentage.
            bar = width - sum(widths.values()) - 2 * len(columns) - 5
            if bar >= SMALLEST_BAR or not less_important:
                break
            columns.remove(less_important.pop(0))
        bar = min(max(bar, SMALLEST_BAR), LARGEST_BAR)
        
        def line(cells, progress):
            # Numbers go right and text goes left
            parts = [format(cells[column], f"{'<' if column in ('name', 'state') else '>'}{widths[column]}") for column in columns]
            parts.insert(1, progress)
            return "  ".join(parts)
        
        full, empty = self.bar_characters
        lines = [line({column: column for column in columns} | {"name": "", "state": ""}, " " * (bar + 5))]
        for row in rows:
            filled = int(row["progress"] * bar)
            # Rounded down, so 100% means that it is done
            lines.append(line(row, f"{full * filled}{empty * (bar - filled)} {int(row['progress'] * 100):3}%"))
        return lines
    
    def row(self, run):
        news = run.news
        return {
            "name": run.name,
            "progress": run.progress,
            "round": f"{news.get('round', 0):{len(str(news['rounds']))}}/{news['rounds']}" if "rounds" in news else "-",
            "wins": show(news.get("wins"), ".0%"),
            "reward": show(news.get("reward"), ".2f"),
            "entropy": show(news.get("entropy"), ".2f"),
            "test": show(news.get("test_wins"), ".0%"),
            "best": show(news.get("best_wins"), ".0%"),
            "steps/s": show(news.get("speed"), ",.0f"),
            "state": run.describe_state(self.presses)
        }
    
    def total_row(self):
        going = [run for run in self.runs if not run.over]
        # Runs that failed would keep it from ever getting to 100%
        counted = [run for run in self.runs if run.state not in ("failed", "not started")]
        if not going:
            state = "finished"
        elif self.presses:
            state = "stopping"
        elif not all(run.ends for run in going):
            state = ""
        elif all(run.progress == 1 for run in going):
            state = "testing"
        else:
            # They run at the same time, so it takes as long as the slowest one
            state = f"{duration(max(0, *(run.ends - time.monotonic() for run in going)))} left"
        return {
            "name": "all", "state": state, "progress": sum(run.progress for run in counted) / max(len(counted), 1),
            "steps/s": show(sum(run.news.get("speed", 0) for run in going) or None, ",.0f"),
            **dict.fromkeys(("round", "wins", "reward", "entropy", "test", "best"), "")
        }
