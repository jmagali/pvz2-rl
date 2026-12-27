import sys; sys.path.insert(0,'.')
import time,torch,ppo; from learning.model import *
torch.set_num_threads(int(sys.argv[1])); torch.manual_seed(0)
g=ppo.Games([ppo.training_environemnt(level='random') for _ in range(48)],7); m=PlantModel(len(g.layers[0]),g.envs[0].choices); o=torch.optim.Adam(m.parameters(),lr=3e-4)
t=time.time()
for _ in range(2): ppo.update(m,o,ppo.play_round(m,g),.01)
print(sys.argv[1],'threads:',round(2*256*48/(time.time()-t)),'steps/s',flush=True)
