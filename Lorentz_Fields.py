import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation as anim
fig=plt.figure(facecolor="lightgray")

#defining Electric and Magnetic fields
def E(x,y):
    Ex, Ey, Ez=500, x, 0
    return np.array([Ex, Ey, Ez])
def B(x,y):
    Bx, By, Bz=0, 0, y*y/50
    return np.array([Bx, By, Bz])

tf=5 # time limit
t=np.linspace(0,10000*tf,10000*tf+1)/10000
dt=t[1]-t[0] # time increment for each updation

#Initializing position and velocity in 2D
x,y=np.zeros(len(t)), np.zeros(len(t))
vx,vy=np.zeros(len(t)), np.zeros(len(t))
#Initial State
x[0],y[0],vx[0],vy[0]=3,2,1000,1000

#Fx=f(x,y), Fy=g(x,y)
mass, q=1,1
for i in range(len(t)-1):
    #Lorentz force 
    ax,ay,az=q*(E(x[i],y[i]) + np.cross(np.array([vx[i],vy[i],0]), B(x[i],y[i])))/mass
    #Approximating changes in v and x for small dt
    vx[i+1], vy[i+1] = vx[i] + ax*dt, vy[i] + ay*dt
    x[i+1], y[i+1] = x[i] + vx[i+1]*dt, y[i] + vy[i+1]*dt

plt.plot(x,y, color="orange")
plt.xlabel("x(m)")
plt.ylabel("y(m)")

p,=plt.plot([],[],"ro")
# plot point updatinf function
def u(n):
    p.set_data([x[n]],[y[n]])
    return(p,)
a=anim(fig, u, frames=range(0, len(t), 30), interval=2)  # skipping every 30 frames as mp4 file becomes too long
plt.grid()

#a.save("results/lorentz_force.mp4", writer="ffmpeg", fps=30)
plt.show()

