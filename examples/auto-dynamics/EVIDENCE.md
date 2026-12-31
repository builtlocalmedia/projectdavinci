# Automotive dynamics research, visual and numerical review

Scope: ten courses, two substantive chapters each, forty original teaching PNGs. Primary technical, institutional and manufacturer sources were retrieved with the web research connector and the relevant evidence read; claims are paraphrased. The prose is first-principles engineering education, not operational tuning, speed testing instructions, emissions defeat advice, alignment specifications, or safety-critical service guidance. Historical manufacturer descriptions are identified as such and not represented as independent test results. Technical illustrations are original abstractions and hypothetical examples unless expressly attributed. No external photographs or copyrighted figures were copied.

## Source and claim map

| Course and lesson | Retrieved material and supported scope | Checks and boundaries |
|---|---|---|
| Standalone 001 | Bosch Motorsport MS 7.8 datasheet (processor and FPGA, network and injection architectures); Haltech Elite 1500 (inputs, communications, recording) | Four-stroke cycle duration is 120,000/rpm ms, 40/20/13.33 ms examples. No calibration values or device recommendation. |
| Standalone 002 | Haltech Elite 2500 feature list (sensors, networks, protection); Bosch MS 7.8; US EPA November 2020 enforcement policy, section 203(a)(3), p. 5 (hardware and software tampering/defeat devices) | Distinguishes ECU architecture, bench/simulation checks and physical validation; no legal exemption claim or advice to disable controls. |
| Engine failure 001 | MAHLE damage guide, especially p. 20, combustion-related broken ring lands, and p. 36 oil film and piston ring damage; physics concepts in OpenStax | Knock is post-spark end-gas autoignition; pre-ignition is ignition before commanded spark. Leading slider-crank inertial term scales with speed squared; simplified normalized 1:4:9, no actual rpm limit. |
| Engine failure 002 | MAHLE bearing failure explanation of oil wedge and overloaded/compromised film; component damage guide pp. 28, 36 | A symptom has multiple possible causes; distinction between supply pressure and local film. No diagnosis or destructive trial. |
| Transmission 001 | OpenStax work and power; Toyota historical Crown constant-mesh transmission with first-two-gear synchronization; Purdue vehicle dynamics course overview | Gear reduction by tooth ratio; 300 N·m, 3/2/1 ratio, final drive 4, assumed aggregate efficiency .9, radius .30 yields 10,800/7,200/3,600 N. All assumptions explicit. |
| Transmission 002 | Toyota's early Crown history and first Prius (December 1997; planetary power split), ZF 2022 PowerLine datasheet p. 3, converter lock-up | Relationships 6,000/4,000/2,000 rpm at identical output speed; no actual shift point or instruction. Distinguishes belt CVT and hybrid power split. |
| Differentials 001 | Eaton open and limited-slip product-explanation pages; independently derived ideal equal torque from symmetry and mean speed constraint | Inside 8/10 outer path radius; ideal open 2×100=200, hypothetical 3:1 with low side 100/high limit 400 -> 400; independent limits 500 N·m. Actual bias depends architecture and wheel state. Rejects misleading colloquial “all torque goes to slipping wheel.” |
| Differentials 002 | Audi October 2023 company facts PDF p.1 (March 1980 quattro coupé first permanent AWD Audi); Eaton torque bias explanation; Purdue overview | Differentiates architecture rather than brand terminology and force from torque. AWD acceleration benefit does not establish braking benefit. |
| Acceleration 001 | Purdue vehicle dynamics topics; OpenStax work and power; DOE Truck Duty Cycle Analysis 2021 p. 7 road-load equation | 3,000 N / masses 1200,1500,1800; 120 kW/6,000 N crossover 20 m/s; envelope only, not vehicle performance prediction; excludes dynamic state and losses. |
| Acceleration 002 | NASA Glenn drag equation; OpenStax kinetic energy; DOE 2021 road-load equation p. 7 | 75,300,675 kJ, differences 225/375 kJ; constant 100 kW arithmetic 2.25/3.75 s; rolling/drag calculations from illustrative coefficients. Distinguishes still-air force/power from moving air reference frames. |
| Tires 001 | Audrey Gaither, MIT Formula SAE thesis (2021), tire selection and force sensitivity pp. 10–13; NHTSA ABS fundamentals p.13 PDF; SAE 2002 Allen et al. abstract variables | Slip definitions, normalized force curves not measured; friction circle is model, actual envelope may differ, vector norm sqrt(.36+.64)=1. |
| Tires 002 | NHTSA TireWise safety guidance; Continental cornering knowledge features; SAE doi:10.4271/2002-01-1182 abstract (condition and tire property sensitivity) | Hypothetical 4 kN ×1, 8×.9=7.2 kN; no universal tire pressure or optimum width. |
| Suspension 001 | MIT thesis pp.13–15 kinematics; Toyota Corona historical lineage 1978 platform redesign (MacPherson front, linked rigid rear axle); Continental alignment explanation | Camber/toe/caster diagram different views, no angle targets. Geometry changes are distinct from actual force. |
| Suspension 002 | OpenStax damped oscillation section; MIT thesis pp.19–20 load transfer distribution; Purdue course description | 1,200 N / 30 and 60 N/mm =40,20 mm; conceptual traces, not damping recommendations or diagnostic curves. |
| Aerodynamics 001 | NASA Glenn drag and lift equations/reference area; DOE road-load presentation p.7 | Example 1.2 kg/m³, CdA .6 and magnitude of downforce coefficient-area 1.0 m²: 144/576 N drag, 240/960 N downforce, 2.88/23.04 kW. Still air, constant coefficients. |
| Aerodynamics 002 | Porsche 13 October 2022 911 GT3 RS press release (860 kg mass-equivalent downforce at 285 km/h) and press kit p.8 (central radiator frees active aero space), NASA lift/drag relations | 860×9.81 =8,436.6 N. Manufacturer-reported total, no implied axle split or measured validation. Circuit context, not a road speed suggestion. |
| Brakes 001 | NHTSA Light Vehicle ABS Research Program p.13 PDF (primary purpose control stability; wheel sensing and pressure modulation); OpenStax energy; Purdue dynamics | Translation 1,600 kg at 15/30 m/s -> 180/720 kJ; not vehicle stopping-distance predictions. |
| Brakes 002 | OpenStax heat capacity; Brembo GT and CCM-R Plus cooling/ventilation engineering; NHTSA-hosted handbook p.198 PDF (fluid contamination, moisture/vapor and braking) | Hypothetical 240 kJ/(6 or 12 kg ×500 J/(kg K))=80/40 K. No component specification or procedure, uniform temperature assumption. |
| Load transfer 001 | OpenStax static force and moment balance; Purdue dynamics; MIT thesis load transfer discussion | 1500 kg×9.81=14715 N; 55/45 split 8093.25/6621.75 N; delta m a h/L=1200 N, totals maintained. Model excludes transient pitch moment, aero, grade and vertical acceleration. |
| Load transfer 002 | OpenStax centripetal force; MIT thesis p.19 lateral distribution; Bosch history (1995 introduction in S-Class with Daimler-Benz); NHTSA 2007 ESC final rule p.1 (individual wheel braking to assist directional control) | 7500 N lateral, 4125 N·m moment, 1.6 and 1.8 m common track -> 2578.125/2291.67 N shifted. Distinguishes transfer from difference between side loads. 4+4=8 vs 2×1.1 + 6×.9=7.6 kN illustrative tire force. Historical rule not current legal advice. |

## Graphics

All figures are generated with `render.py` at 1200×760 pixels (Matplotlib, dark background). There are exactly two unique PNGs per lesson, tied by relative Markdown path and meaningful alternative text to the relevant explanation. Reviewed five contact sheets of eight graphics at 600×380 scaled size and checked the angle illustration at full resolution. Figures use distinct labels, high contrast and explanatory source or model-boundary captions. All numerical chart data is checked with `verify.py`. No third-party media rights reliance.

## Reproduce

From the repository root:

```
python examples/auto-dynamics/render.py
python examples/auto-dynamics/verify.py
```

The verifier checks course paths, prose word counts, resource format, unique figures, image decode and dimensions, and all illustrated numerical relationships. Actual product sources are recorded in the associated lesson footers. Data references are historical/attributed or model assumptions; no operating limits are established for specific engines or vehicles.
