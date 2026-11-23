# EMG Bicep Flexion/Extension Classifier

## Team
| Code | GitHub user              | Role               | AI tool |
|------|--------------------------|--------------------|---------|
| [code1] | @[FatimaMtz08]        | Recording          | Claude  |
| [code2] | @[NataliaGarza1227]   | Coding and tinyML  | Claude  |
| [code3] | @[anotniocarrillo987] | Analysis           | Gemini  |

## 1. Data acquisition
30 recordings, 150 trials, 6 sessions, 1 person.
Gel electrodes 2 cm apart on biceps brachii. ~28 samples per second.
Arduino Uno, 10-bit ADC. Signal hardware-filtered before ADC.
Custom analog circuit with instrumentation amplifier, band-pass, 
notch filter and full-wave rectifier.

## 2. Task
Bicep flexion (curl up) and return to rest.
Two classes: movement and rest.

## 3. Trial timing
Rest 2s, movement 3s, rest 2s. 5 repetitions per recording.
Subject follows cue video.

## 4. Sessions
6 sessions across 3 days. Electrodes removed and reapplied each session.
Sessions 1–2: 2024-11-19 (train).
Sessions 3–4: 2024-11-20 (train).
Sessions 5–6: 2024-11-21 (test).

## 5. Cleaning
Signal hardware band-passed (20–450 Hz), notched (60 Hz) and 
rectified by analog circuit before ADC.
Software envelope applied (low-pass Butterworth, 1.5 Hz cutoff).
Threshold 0.07V separates movement from rest.
Rejection criteria: missing samples, flat-line dropout.
0 of 30 recordings rejected.

## 6. Fair split
Sessions 1–4 → train (20 recordings).
Sessions 5–6 → test (10 recordings).
No session appears in both sets.
Test accuracy: 91.5% — goal of 75% achieved.