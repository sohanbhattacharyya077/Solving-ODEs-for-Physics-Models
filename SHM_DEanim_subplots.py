import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation as anim

w=np.pi
t=np.linspace(0,5000,5000)/1000
fig, ax=plt.subplots(1,2,figsize=(10,4))

x0,v0=2,3 #Initial state
dt=0.001
x,v=[x0],[v0] # a0=-(w**2)*x0, x=x0, v=v0
for s in range(len(t)-1):
    a=-(w**2)*x[s]  # w**2=k/m
    v.append(v[s]+a*dt) 
    x.append(x[s]+v[s]*dt)

x=np.array(x)
v=np.array(v)  # for velocity

ax[0].plot(t,x)
ax[1].plot(x,v, color="red") #Phase space

ax[0].set_title("SHM x vs t")
ax[0].set_xlabel("Time (s)")
ax[0].set_ylabel("Displacement (m)")
ax[1].set_title("SHM Phase Space")
ax[1].set_xlabel("Displacement (m)")
ax[1].set_ylabel("Velocity (m/s)")  # ... adding labels

p,=ax[1].plot([],[],"go")
#update function
def f(n): 
    p.set_data([x[n],x[n]],[0,v[n]])
    return p,
a=anim(fig, f, frames=range(0, len(t), 20), interval=10) # for a shorter viideo, skipping every 20 frames

ax[0].grid()
ax[1].grid()

a.save("results/SHM_animation.gif", writer="pillow", fps=30, dpi=100)
plt.show()