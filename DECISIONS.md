# Decisions

## Part 7 — Features
Chose: MAV (Mean Absolute Value), RMS (Root Mean Square), and Zero 
Crossings per window of 7 samples (~250ms at 28Hz), with step size 
of 3 samples (50% overlap).
Reason: our signal is rectified so amplitude-based features (MAV, RMS) 
separate movement from rest clearly. Zero Crossings adds frequency 
information at no extra cost. All three features are simple enough 
to compute on an Arduino.
Not understood yet: whether frequency-domain features like median 
frequency would improve results given our low sampling rate of 28Hz.

## Part 8 — Model
Chose: Random Forest (n_estimators=50, max_depth=5, class_weight=balanced).
Reason: highest cross-validation accuracy on training sessions — 85.7% 
vs 84.6% for KNN and 84.7% for SVM. The class_weight=balanced parameter 
was added to handle the imbalance between movement and rest windows.
Final test accuracy on unseen sessions: 91.5%.
Not understood yet: how the forest combines individual trees to draw 
the border between movement and rest in 3D feature space.

## Part 9 — Route
Chose: model runs on Arduino via emlearn (TinyML, MIT license, free).
emlearn converts the scikit-learn Random Forest to a C header file 
(emg_model.h) that compiles directly into the Arduino sketch.
Records saved to ThingSpeak with timestamp, prediction, session 
and electrode metadata via Python Serial bridge.
Reason: works without a laptop present, closer to real clinical use.
Not understood yet: how to send records directly from Arduino to 
the cloud without a computer as intermediary (requires WiFi shield).