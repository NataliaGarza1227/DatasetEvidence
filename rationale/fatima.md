# Rationale — [Fatima]

## Decision: MAV, RMS and Zero Crossings as features

Our group chose three time-domain features: Mean Absolute Value, 
Root Mean Square and Zero Crossings, extracted from 7-sample windows 
with 50% overlap. I support MAV and RMS because our signal is 
rectified, so amplitude directly reflects muscle activation — 
movement windows have consistently higher energy than rest. I have 
some doubt about Zero Crossings since our sampling rate is only 28Hz, 
which may be too low to capture meaningful frequency information. 
A higher sampling rate would give ZC more discriminative power. 
Despite this, the model reached 91.5% accuracy so the features 
work well enough for this task.

Source: Phinyomark A, Phukpattaranont P, Limsakul C. Feature 
reduction and selection for EMG signal classification. 
Expert Systems with Applications, 2012.