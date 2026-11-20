# Recording Protocol — Bicep Flexion and Extension

## Movement
The subject flexes the right bicep (curl up) and returns to rest.
Two classes: movement and rest.

## Electrode placement
- Two gel electrodes placed 2 cm apart along the belly of the biceps brachii
- Ground electrode on the elbow (bony landmark)
- Skin prepared with alcohol wipe and allowed to dry 60 seconds

## Trial timing
Rest 2s → Movement 3s → Rest 2s.
5 repetitions per recording. Subject follows cue video.

## Sessions
6 sessions across 3 days. Electrodes removed and reapplied at every session.
- Sessions 1–2: 2024-11-19 (train)
- Sessions 3–4: 2024-11-20 (train)
- Sessions 5–6: 2024-11-21 (test)

## Hardware filter (applied before Arduino ADC)
- Instrumentation amplifier, gain ~1000
- Band-pass filter: 20–450 Hz
- Notch filter: 60 Hz
- Full-wave rectifier
Source: circuit schematic

## Software filter (applied in Python)
- Amplitude envelope: low-pass Butterworth, order 2, cutoff 1.5 Hz
- Threshold: 0.07 V — above = movement, below = rest
Source: scipy.signal.butter documentation

## Rejection criteria
- Missing samples (NaN)
- Flat-line dropout (≥10 consecutive flat samples)
- Result: 0 of 30 recordings rejected

## Agreement
- [NataliaGarzaCantú]: I read the method and I agree.
- [AntonioCarrilloLópez]: I read the method and I agree.
- [FátimaMartínez]: I read the method and I agree.