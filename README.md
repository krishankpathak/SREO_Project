# SREO_Project
📘 Combustion as a Self-Regulating Energy Organism (SREO)
🔍 Overview

This repository presents a full research work titled:

Combustion as a Self-Regulating Energy Organism (SREO)

developed under:

Category: Energy Efficiency, Policy and Sustainability
Subcategory: Control & Automation in Power Plants for Flexibility and Efficiency
Conference: Bharat Electricity Summit 2026
🎯 Problem Context

The increasing penetration of renewable energy has fundamentally altered the operating regime of thermal power plants.

As observed in the paper:

Plants designed for steady base-load now undergo:
rapid ramping (±3–5% per minute)
deep part-load operation
frequent cycling

This results in:

Severe thermal gradients
Low-cycle fatigue in Cr–Mo components
NOx emission spikes during ramping
Accelerated material degradation
Reduced operational efficiency
⚠️ Core Limitation in Existing Systems

Conventional combustion control systems:

PID Controllers
Standard Model Predictive Control (MPC)

are designed for:

Setpoint tracking
Short-term efficiency

They do NOT account for:

Cumulative fatigue damage
Emission transients during ramping
Long-term structural degradation

As explicitly highlighted:

Structural consumption and emission risks occur without feedback into control decisions

💡 Proposed Concept: SREO

This work introduces a new paradigm:

Combustion as a Self-Regulating Energy Organism (SREO)

🔬 Definition

SREO models combustion as:

A state-aware system
With internal memory
Capable of long-horizon self-regulation

Rather than:

reacting to measurements

It:

anticipates structural and emission consequences

🧠 Core Innovation

The key innovation is:

➤ Embedding physical degradation and emission dynamics inside the control loop

Specifically:

Thermal Fatigue as an Internal State
NOx Emission Dynamics as a Predictive Constraint
Augmented-State Model Predictive Control
⚙️ Technical Framework
1️⃣ Thermal Fatigue Modeling

Based on Coffin–Manson low-cycle fatigue theory:

𝐷
(
𝑡
+
1
)
=
𝐷
(
𝑡
)
+
(
Δ
𝜀
(
𝑡
)
)
𝑚
𝐶
D(t+1)=D(t)+
C
(Δε(t))
m
	​


Where:

𝐷
(
𝑡
)
D(t) → cumulative damage
Δ
𝜀
Δε → thermally induced strain
Material: Cr–Mo steels (P22, T91)

Strain is computed as:

Δ
𝜀
=
𝛼
𝑇
Δ
𝑇
Δε=α
T
	​

ΔT
2️⃣ NOx Emission Modeling

Derived from Zeldovich thermal NO mechanism:

𝑁
𝑂
𝑥
∝
exp
⁡
(
−
𝐸
𝑎
𝑅
𝑇
𝑓
𝑙
𝑎
𝑚
𝑒
)
NO
x
	​

∝exp(−
RT
flame
	​

E
a
	​

	​

)

With:

𝑇
𝑓
𝑙
𝑎
𝑚
𝑒
=
𝑇
𝑠
𝑠
+
𝑘
𝑟
𝑃
˙
𝑟
𝑎
𝑚
𝑝
T
flame
	​

=T
ss
	​

+k
r
	​

P
˙
ramp
	​


This captures:

temperature overshoot
ramp-induced emission spikes
3️⃣ Augmented-State Representation

System state becomes:

𝑥
𝑎
𝑢
𝑔
(
𝑡
)
=
[
𝑥
(
𝑡
)
,
𝐷
(
𝑡
)
]
x
aug
	​

(t)=[x(t),D(t)]

This is the core SREO shift:

Control decisions depend on both current state and accumulated system history.

4️⃣ Control Objective
𝐽
=
∑
(
𝛼
𝑁
𝑂
𝑥
2
+
𝛽
𝐷
+
𝛾
Δ
𝑢
2
)
J=∑(αNO
x
2
	​

+βD+γΔu
2
)

Where:

𝑁
𝑂
𝑥
NO
x
	​

 → emission penalty
𝐷
D → fatigue penalty
Δ
𝑢
Δu → actuation smoothness
5️⃣ Optimization Type
Convex Quadratic Programming
Real-time solvable
Constraint-aware
🧪 Simulation Framework

As implemented in the paper:

Renewable-driven ramp scenarios
±3–5% load variation
Linearized boiler dynamics
Thermoelastic strain computation
📊 Key Results

From simulation (page 6):

~37% reduction in cumulative fatigue damage
Significant suppression of NOx spikes
Smoother fuel-air control
No loss in load tracking performance
📈 Engineering Interpretation

The results imply:

Reduced thermal stress amplitude
Slower fatigue accumulation
Potential 50–60% service life improvement (relative estimate)
⚙️ Why This Matters

This work directly addresses:

Renewable-driven cycling stress
Emission compliance risk
Flexibility vs durability trade-off

It enables:

Flexible operation without accelerating plant degradation

🧩 What Makes This Different

This is NOT:

Standard MPC
Pure efficiency optimization
AI-only control

This IS:

Physics-integrated control design
Damage-aware optimization
Long-horizon operational intelligence
📂 Repository Structure
/paper          → Full research paper (PDF)
/models         → Mathematical formulations
/simulations    → Scenario definitions
/figures        → Graphs and results
/docs           → Derivations and notes
📊 Figures Included (From Paper)
Load ramp profile (renewable-driven)
Temperature response under ramping
NOx variation vs ramp rate
Fatigue accumulation comparison (PID vs MPC)
NOx transient suppression plots
⚠️ Limitations

As clearly stated in the paper:

Reduced-order modeling (not full CFD/FEA)
No creep-fatigue interaction
Linearized plant dynamics
Requires real plant validation
🔮 Future Scope
Digital twin integration
Nonlinear MPC extension
Real-time SCADA implementation
Multi-unit coordinated control
📚 References

Core theoretical foundations include:

Coffin–Manson fatigue theory
Zeldovich NO kinetics
Industrial MPC frameworks
👨‍💻 Author

Krishan Kant Pathak
B.Tech Mechanical Engineering
University of Lucknow

📬 Contact

📧 kkpathak2715@gmail.com

⭐ Final Positioning

This project represents a shift from:

performance-based combustion control

to:

state-aware, degradation-conscious, emission-regulated intelligent combustion systems

It provides a practically implementable pathway to operate thermal plants in renewable-heavy grids without compromising structural integrity or environmental compliance.
