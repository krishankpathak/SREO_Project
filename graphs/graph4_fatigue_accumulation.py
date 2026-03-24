import matplotlib
matplotlib.use("Agg")

import numpy as np
import matplotlib.pyplot as plt
import os

# ---- Absolute project root ----
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG_DIR = os.path.join(BASE_DIR, "results", "figures")
os.makedirs(FIG_DIR, exist_ok=True)

# ---- Time vector ----
t = np.arange(0, 500)

# ---- Simulated temperature oscillation due to ramping ----
T = 500 + 40*np.sin(t/30)

# ---- Thermal strain ----
alpha = 1.2e-5
T_ref = 500
strain = alpha * (T - T_ref)

# ---- Coffin–Manson parameters ----
C = 0.01
m = 2.0

# ---- Damage accumulation ----
D = np.zeros_like(t, dtype=float)

for k in range(1, len(t)):
    delta_eps = abs(strain[k] - strain[k-1])
    D[k] = D[k-1] + (delta_eps / C)**m

plt.figure(figsize=(8,5))
plt.plot(t, D)
plt.xlabel("Time")
plt.ylabel("Cumulative Damage Index")
plt.title("Cumulative Thermal Fatigue Damage")
plt.tight_layout()

save_path = os.path.join(FIG_DIR, "fig4_fatigue_damage.png")
plt.savefig(save_path, dpi=300)
plt.close()

print("Figure saved at:")
print(save_path)
