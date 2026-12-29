"""Recompute numerical educational models in the eight Priority 1 origin lessons."""
from math import isclose

def check(label, actual, expected, tolerance=1e-8):
    assert isclose(actual, expected, rel_tol=tolerance, abs_tol=tolerance), (label, actual, expected)
    print(f"{label}: {actual:.8g}")

# Jet propulsion, equal-thrust simplified one-dimensional flows.
u = 250
for mass_flow, exit_speed, kinetic, wake, efficiency in (
    (100, 350, 3e6, .5e6, 5/6),
    (50, 450, 3.5e6, 1e6, 5/7),
):
    thrust = mass_flow * (exit_speed - u)
    dke = .5 * mass_flow * (exit_speed**2 - u**2)
    check("thrust (N)", thrust, 10000)
    check("kinetic flow power (W)", dke, kinetic)
    check("useful propulsive power (W)", thrust*u, 2.5e6)
    check("remaining wake power (W)", dke-thrust*u, wake)
    check("propulsive efficiency", thrust*u/dke, efficiency)

# Simplified axial stress and elastic deformation, MPa and mm.
stress = 4000 / 20
check("tensile stress (MPa)", stress, 200)
check("200 GPa elongation (mm)", stress/200000*500, .5)
check("70 GPa elongation (mm)", stress/70000*500, 10/7)

# Nuclear energy accounting, exact SI light speed and documented NIF target energies.
energy = 1e-6 * 299792458**2
check("one milligram mass equivalence (J)", energy, 8.987551787368176e10)
check("one milligram mass equivalence (kWh)", energy/3.6e6, 24965.42163157827)
check("NIF target gain", 3.15/2.05, 63/41)
check("NIF target energy excess (%)", (3.15/2.05-1)*100, 2200/41)
check("gross electric power (MW)", 3000/3, 1000)
check("heat rejected (MW)", 3000-1000, 2000)

# Robotics line throughput and illustrative overall equipment effectiveness.
before = [3600/t for t in (20, 30, 12)]
check("initial throughput ceiling", min(before), 120)
check("new throughput ceiling", min(300, *before[1:]), 120)
check("OEE-style product", .9*.95*.98, .8379)
check("expected good units per hour", 120*.9*.95*.98, 100.548)

# Heat engine/heat pump accounting and reversible ceiling.
check("internal-energy difference (J)", 500-150, 350)
check("total entropy generation (J/K)", 100/300-100/600, 1/6)
check("Carnot ceiling at 600 K", 1-300/600, .5)
check("Carnot ceiling at 900 K", 1-300/900, 2/3)
check("useful engine work (MJ)", 600*.4, 240)
check("engine heat rejection (MJ)", 600-600*.4, 360)
check("heating COP", 10/3, 10/3)
check("heat pump delivered energy", 7+3, 10)

# Stylized textile bottleneck.
a, b = min(24, 8, 12, 20), min(24, 32, 12, 20)
check("old textile throughput", a, 8)
check("new textile throughput", b, 12)
check("relative production improvement", (b-a)/a, .5)

# Supply-chain buffer and common-cause conditional probability.
check("inventory coverage (days)", 4200/600, 7)
check("shortfall (units)", (10-7)*600, 1800)
independent = .05**2
correlated = .02 + .98*independent
check("independent joint failure", independent, .0025)
check("common-cause modeled joint failure", correlated, .02245)
check("risk multiple", correlated/independent, 8.98)

# Marine freight rotation, cargo deductible and hypothetical route cost.
check("40-day rotations/year", 365/40, 9.125)
check("50-day rotations/year", 365/50, 7.3)
check("annual rotation reduction", 1-(365/50)/(365/40), .2)
check("hypothetical claim less deductible", 200000-25000, 175000)
check("incremental operating cost", 8*55000, 440000)
check("illustrative cost difference", 500000-440000, 60000)
print("All numerical checks passed.")
