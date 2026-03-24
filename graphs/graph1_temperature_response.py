import matplotlib
matplotlib.use("Agg")

import numpy as np
import matplotlib.pyplot as plt
import os

# Get absolute project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG_DIR = os.path.join(BASE_DIR, "results", "figures")

os.makedirs(FIG_DIR, exist_ok=True)

dt = 1
t = np.arange(0, 500, dt)

u = np.zeros_like(t)
u[100:300] = 5

T = np.zeros_like(t, dtype=float)
for k in range(1, len(t)):
    T[k] = T[k-1] + 0.02*(u[k] - 0.5*T[k-1])

plt.figure(figsize=(8,5))
plt.plot(t, T)
plt.xlabel("Time")
plt.ylabel("Temperature")
plt.title("Boiler Temperature Response Under Ramp")
plt.tight_layout()

save_path = os.path.join(FIG_DIR, "fig1_temperature.png")
plt.savefig(save_path, dpi=300)
plt.close()

print("Figure saved at:")
print(save_path)
