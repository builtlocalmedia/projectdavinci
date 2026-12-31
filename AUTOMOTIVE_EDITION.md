# Edition 1.19.0 — Automotive Engineering & Performance

Forty courses, eighty original chapters and 160 original teaching graphics. Five optional reading sequences move from first principles to complete vehicle systems and documented performance-engine families. The lessons explain underlying mechanisms, trade-offs, failure modes and historical development. No quizzes or mandatory assessments.

## Engine fundamentals

- [How a Combustion Engine Works](courses/auto-how-a-combustion-engine-works/course.json) — Four-stroke cycles, pressure work, efficiency and combustion.
- [Horsepower and Torque](courses/auto-horsepower-and-torque/course.json) — Torque, rotational speed, output curves and delivered work.
- [Engine Architecture](courses/auto-engine-architecture/course.json) — Cylinder geometry, balancing, mechanical layouts and packaging.
- [Engine Airflow](courses/auto-engine-airflow/course.json) — Gas density, volumetric efficiency and dynamic intake and exhaust behavior.
- [Camshafts and Valvetrain Engineering](courses/auto-camshafts-and-valvetrain-engineering/course.json) — Valve lift, duration, phase, airflow and dynamic forces.
- [The Science of Automotive Fuel](courses/auto-science-of-automotive-fuel/course.json) — Fuel chemistry, octane, evaporation, stoichiometry and energy.
- [Engine Cooling and Lubrication](courses/auto-engine-cooling-and-lubrication/course.json) — Heat transfer, cooling systems, lubrication and bearing behavior.
- [Building a High-Performance Engine](courses/auto-building-a-high-performance-engine/course.json) — Mechanical load paths, strength, fatigue and dimensional stability.

## Forced induction and power adders

- [The Science of Turbocharging](courses/auto-science-of-turbocharging/course.json) — Turbine energy, compression, compressor maps and flow constraints.
- [Supercharger Engineering](courses/auto-supercharger-engineering/course.json) — Mechanical compressor architectures, drive work and thermal consequences.
- [The Science of Nitrous Oxide](courses/auto-science-of-nitrous-oxide/course.json) — Oxidizer chemistry, combustion, cooling and hazardous-system constraints.
- [Intercooling and Charge Air Management](courses/auto-intercooling-and-charge-air-management/course.json) — Heat exchange, charge density, pressure losses and transient heat soak.
- [Advanced Forced Induction](courses/auto-advanced-forced-induction/course.json) — Parallel, sequential and compound architectures and their limitations.

## Engine tuning and management

- [Understanding the ECU](courses/auto-understanding-the-ecu/course.json) — Real-time control, sensors, actuators and protective feedback.
- [Fuel Mapping](courses/auto-fuel-mapping/course.json) — Air-fuel accounting, lambda, closed-loop feedback and calibration interpretation.
- [Ignition Timing](courses/auto-ignition-timing/course.json) — Combustion timing, crank angle, cylinder pressure, knock and control limits.
- [Boost Control and Management](courses/auto-boost-control-and-management/course.json) — Pressure regulation, actuator feedback, response and operating limits.
- [Automotive Sensors](courses/auto-automotive-sensors/course.json) — Pressure, flow, temperature, oxygen and rotational measurements.
- [Reading a Dyno Graph](courses/auto-reading-a-dyno-graph/course.json) — Power measurements, torque curves, measurement boundaries and repeatability.
- [Automotive Datalogging](courses/auto-automotive-datalogging/course.json) — Telemetry, sample rates, causal interpretation and fault evidence.
- [Standalone Engine Management](courses/auto-standalone-engine-management/course.json) — Controller architecture, compatibility, failure management and validation.
- [The Science of Engine Failure](courses/auto-science-of-engine-failure/course.json) — Abnormal combustion, fatigue, heat and oiling failure mechanisms.

## Vehicle performance engineering

- [Transmission Engineering and Gear Ratios](courses/auto-transmission-engineering-and-gear-ratios/course.json) — Gear reduction, torque, efficiency and transmission architectures.
- [Differentials and Drivetrain Systems](courses/auto-differentials-and-drivetrain-systems/course.json) — Wheel-speed differences, drive torque distribution and traction.
- [The Physics of Vehicle Acceleration](courses/auto-physics-of-vehicle-acceleration/course.json) — Net force, mass, energy, wheel power, traction and resistance.
- [Tire Engineering and Traction](courses/auto-tire-engineering-and-traction/course.json) — Contact forces, rubber deformation, temperature and combined grip.
- [Suspension Geometry and Vehicle Handling](courses/auto-suspension-geometry-and-vehicle-handling/course.json) — Wheel geometry, compliance, ride, damping and cornering.
- [Automotive Aerodynamics and Downforce](courses/auto-automotive-aerodynamics-and-downforce/course.json) — Pressure, drag, aerodynamic load and design trade-offs.
- [Braking Systems and Thermal Management](courses/auto-braking-systems-and-thermal-management/course.json) — Energy dissipation, brake forces, fade and repeated thermal duty.
- [Weight Distribution and Weight Transfer](courses/auto-weight-distribution-and-weight-transfer/course.json) — Static loading, load transfer, center of gravity and dynamic balance.
- [Drag Racing Engineering](courses/auto-drag-racing-engineering/course.json) — Sanctioned competition timing, wheel force, power and energy limits.
- [Circuit Racing Engineering](courses/auto-circuit-racing-engineering/course.json) — Cornering force, aero loads, sustainable pace and endurance energy accounting.

## Legendary performance engines

- [Toyota 2JZ-GTE](courses/auto-toyota-2jz-gte/course.json) — The A80 Supra's straight-six, factory variants and sequential induction.
- [Nissan RB26DETT](courses/auto-nissan-rb26dett/course.json) — The Skyline GT-R powertrain, torque distribution and documented competition variants.
- [GM LS and LT Engines](courses/auto-gm-ls-and-lt-engines/course.json) — Small-block architecture, platform evolution and direct injection.
- [Honda K-Series and B-Series](courses/auto-honda-k-and-b-series/course.json) — VTEC, high-speed airflow and evolution into the K-series.
- [Mazda Rotary Engines](courses/auto-mazda-rotary-engines/course.json) — Wankel chamber cycles, nominal displacement, seals and RX-7 induction.
- [The HEMI and Hellcat](courses/auto-hemi-and-hellcat/course.json) — Factory supercharged V8 development, load paths and heat rejection.
- [Ford Coyote V8](courses/auto-ford-coyote-v8/course.json) — Overhead-cam architecture, phased valve control and generation-specific fuel systems.
- [BMW B58 and S58](courses/auto-bmw-b58-and-s58/course.json) — Modern inline-six platforms, charge cooling and application-specific performance design.

## Editorial integration

Each new course includes two substantial chapters, four unique original figures and linked resources. Original diagrams and charts were chosen instead of photographs to explain mechanisms and avoid licensing ambiguities. All 240 related-lesson links connect to established PDV physics, materials, controls and other automotive lessons. The tuning chapters teach calibration principles and interpretation rather than vehicle-specific hazardous procedures; motorsport lessons refer to sanctioned competition. No application code, legacy package body, or Atlas content is modified. Existing package identities and prior catalog/taxonomy/asset/path prefixes are preserved. The course classification is introductory in the existing schema, not a claim of exhaustive professional certification.

## Evidence and reproducibility

- [Foundations evidence](examples/auto-foundations/EVIDENCE.md), [renderer](examples/auto-foundations/render.py), [verifier](examples/auto-foundations/verify.py).
- [Controls evidence](examples/auto-controls/EVIDENCE.md), [renderer](examples/auto-controls/render.py), [verifier](examples/auto-controls/verify.py).
- [Dynamics evidence](examples/auto-dynamics/EVIDENCE.md), [renderer](examples/auto-dynamics/render.py), [verifier](examples/auto-dynamics/verify.py).
- [Legends evidence](examples/auto-legends/EVIDENCE.md), [renderer](examples/auto-legends/render.py), [verifier](examples/auto-legends/verify.py).
- [Integration baseline](examples/auto-integration/baseline.json), [lesson ledger](examples/auto-integration/lesson-ledger.json), [builder](examples/auto-integration/build.py), [integration verifier](examples/auto-integration/check.py).

Source-based checks and arithmetic review were performed by producing tracks; not an independent engineering certification. Numeric models use explicitly stated simplifying assumptions. Native iOS and browser rendering are not runtime-tested. The prior China verifier now bounds its exact asset check to the original edition slice and permits additive global growth, while retaining its original-course checks.
