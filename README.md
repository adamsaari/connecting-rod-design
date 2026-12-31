# 50cc Connecting Rod Redesign

A design study to make a small engine's connecting rod lighter while still meeting its strength targets. The rod uses published Honda CRF50F dimensions, and the starting design is my own.

**Result:** 21.9% less mass (121.1 g to 94.6 g), with every safety target met.

| | Baseline | Final | Target |
|---|---|---|---|
| Mass | 121.14 g | 94.62 g | |
| Yield safety factor | 5.7 | 5.3 | 2.0 |
| Fatigue safety factor | 2.03 | 1.74 | 1.5 |
| Buckling safety factor | 12.6 | 7.3 | 5.0 |

## How it works

1. **Loads (Python):** calculates the force on the rod through a full engine cycle.
2. **Baseline (SolidWorks):** models a starting rod and checks the FEA against hand calculations.
3. **Sweep (MATLAB):** compares 99 shank sizes for mass, yield, fatigue and buckling.
4. **Redesign (SolidWorks FEA):** tests three redesigns and adjusts the fillets where fatigue was tightest.

![Rod force over one engine cycle](rod-forces.png)

![MATLAB sweep results](matlab-plot.png)

The full write-up is in [connecting-rod-report.pdf](connecting-rod-report.pdf).

## Files

| File | What it does |
|---|---|
| `piston.py` | Piston position and acceleration |
| `rod_forces.py` | Cylinder pressure and rod force, saved to `rod_forces.csv` |
| `rod_sweep.m` | Shank size sweep |

## Running it

```
pip install numpy matplotlib
python rod_forces.py
```

Open `rod_sweep.m` in MATLAB and click Run.

## Limits

- This is a simulation study. The rod has not been built or tested.
- Peak pressure (50 bar), piston assembly mass, top speed and steel properties are estimates. At 70 bar, the final fatigue safety factor drops to about 1.45, below the target.
- Buckling was checked by hand calculation, not FEA.

I used Claude (AI) for guidance on the code and the project steps.
