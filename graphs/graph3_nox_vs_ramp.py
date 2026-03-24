import matplotlib
matplotlib.use("Agg")

import numpy as np
import matplotlib.pyplot as plt
import os
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

# -----------------------------
# Project Save Directory
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIG_DIR = os.path.join(BASE_DIR, "results", "figures")
os.makedirs(FIG_DIR, exist_ok=True)

# -----------------------------
# Generate Synthetic Ramp Data
# -----------------------------
np.random.seed(42)

ramp_rate = np.linspace(0, 10, 500)
true_relation = 5 + 2.5 * ramp_rate
noise = np.random.normal(0, 3, size=ramp_rate.shape)

nox = true_relation + noise

# -----------------------------
# Linear Regression
# -----------------------------
X = ramp_rate.reshape(-1,1)
model = LinearRegression()
model.fit(X, nox)

nox_pred = model.predict(X)
r2 = r2_score(nox, nox_pred)

# -----------------------------
# Plot
# -----------------------------
plt.figure(figsize=(8,5))

plt.scatter(ramp_rate, nox, alpha=0.4, label="Simulated Data")
plt.plot(ramp_rate, nox_pred, color="red",
         linewidth=2,
         label=f"Linear Fit (R² = {r2:.3f})")

plt.xlabel("Ramp Rate")
plt.ylabel("NOx Emission")
plt.title("Impact of Ramp Rate on NOx Emission")
plt.legend()
plt.grid(True)
plt.tight_layout()

save_path = os.path.join(FIG_DIR, "fig3_nox_vs_ramp.png")
plt.savefig(save_path, dpi=600)
plt.close()

print("Graph 3 generated successfully at:")
print(save_path)
