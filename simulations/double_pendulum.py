import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Constants
G = 9.81  # m/s^2
L1 = 1.0  # length of pendulum 1 in m
L2 = 1.0  # length of pendulum 2 in m
M1 = 1.0  # mass of pendulum 1 in kg
M2 = 1.0  # mass of pendulum 2 in kg

def derivatives(state, t):
    theta1, z1, theta2, z2 = state
    
    delta = theta2 - theta1
    den1 = (M1 + M2) * L1 - M2 * L1 * np.cos(delta) * np.cos(delta)
    theta1_dot = z1
    z1_dot = (M2 * L1 * z1**2 * np.sin(delta) * np.cos(delta) +
              M2 * G * np.sin(theta2) * np.cos(delta) +
              M2 * L2 * z2**2 * np.sin(delta) -
              (M1 + M2) * G * np.sin(theta1)) / den1
              
    den2 = (L2 / L1) * den1
    theta2_dot = z2
    z2_dot = (-M2 * L2 * z2**2 * np.sin(delta) * np.cos(delta) +
              (M1 + M2) * G * np.sin(theta1) * np.cos(delta) -
              (M1 + M2) * L1 * z1**2 * np.sin(delta) -
              (M1 + M2) * G * np.sin(theta2)) / den2
              
    return np.array([theta1_dot, z1_dot, theta2_dot, z2_dot])

# Initial state: [theta1, omega1, theta2, omega2]
state = np.array([np.pi/2, 0, np.pi/2, 0])
dt = 0.02
t = np.arange(0, 20, dt)

# RK4 Integration
def rk4_step(state, dt, t):
    k1 = derivatives(state, t)
    k2 = derivatives(state + 0.5 * dt * k1, t + 0.5 * dt)
    k3 = derivatives(state + 0.5 * dt * k2, t + 0.5 * dt)
    k4 = derivatives(state + dt * k3, t + dt)
    return state + (dt / 6.0) * (k1 + 2*k2 + 2*k3 + k4)

history = []
curr_state = state
for i in range(len(t)):
    history.append(curr_state)
    curr_state = rk4_step(curr_state, dt, t[i])
history = np.array(history)

# Coordinates
x1 = L1 * np.sin(history[:, 0])
y1 = -L1 * np.cos(history[:, 0])
x2 = x1 + L2 * np.sin(history[:, 2])
y2 = y1 - L2 * np.cos(history[:, 2])

# Plotting
fig, ax = plt.subplots(figsize=(6, 6))
ax.set_xlim(-2.2, 2.2)
ax.set_ylim(-2.2, 2.2)
ax.set_aspect('equal')
ax.grid(True, linestyle='--', alpha=0.6)
ax.set_title("Double Pendulum Simulation", color='white')
fig.patch.set_facecolor('#09090b')
ax.set_facecolor('#09090b')
ax.tick_params(colors='white')

line, = ax.plot([], [], 'o-', lw=2, color='#3b82f6', markersize=8)
trace, = ax.plot([], [], '-', lw=1, color='#3b82f6', alpha=0.3)

def init():
    line.set_data([], [])
    trace.set_data([], [])
    return line, trace

def update(i):
    # Pendulum arms
    line.set_data([0, x1[i], x2[i]], [0, y1[i], y2[i]])
    # Trace path
    start = max(0, i - 100)
    trace.set_data(x2[start:i], y2[start:i])
    return line, trace

ani = FuncAnimation(fig, update, frames=len(t), init_func=init, blit=True, interval=20)
ani.save('simulations/double_pendulum.gif', writer='pillow', fps=30)
plt.close()
