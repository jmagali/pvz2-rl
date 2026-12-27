"""Runs every check side by side and says what failed. Takes about a minute: python checks/run_all.py"""
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).parent.parent
GYMNASIUM = """
import warnings; warnings.filterwarnings("ignore")
from gymnasium.utils.env_checker import check_env
from simulation.environment import training_environemnt
for level in ("level_1", "random"):
    check_env(training_environemnt(level=level))
print("ok   follows the rules of Gymnasium")
"""
# These need more than their own name to run
SKIP = {"run_all", "each", "same_env", "simple_player", "speed"}

if __name__ == "__main__":
    environment = os.environ | {"SDL_VIDEODRIVER": "dummy", "PYGAME_HIDE_SUPPORT_PROMPT": "1", "PYTHONDONTWRITEBYTECODE": "1"}
    scratch = tempfile.mkdtemp()
    commands = {path.stem: [str(path), scratch] for path in sorted((ROOT / "checks").glob("*.py")) if path.stem not in SKIP}
    commands["gymnasium"] = ["-c", GYMNASIUM]
    
    running = {
        name: subprocess.Popen([sys.executable, *command], cwd=ROOT, env=environment, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        for name, command in commands.items()
    }
    failed = 0
    for name, process in running.items():
        output, _ = process.communicate()
        bad = [line for line in output.splitlines() if re.search(r"FAIL|False\b|Error", line)]
        failed += bool(bad or process.returncode)
        print(f"{'FAILED' if bad or process.returncode else 'passed'}  {name}")
        for line in bad or (output.splitlines()[-3:] if process.returncode else []):
            print(f"        {line}")
    print("Everything passed" if not failed else f"{failed} of {len(running)} failed")
    sys.exit(failed > 0)
