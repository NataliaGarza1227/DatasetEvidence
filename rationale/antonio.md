# Rationale — [Antonio]

## Decision: Amplitude-based labeling instead of time-based

Our group decided to label movement and rest using an amplitude 
threshold on the envelope signal (0.07V) instead of fixed time 
windows. I support this decision because our signal was rectified 
and sampled irregularly at ~28Hz, which made time-based labeling 
drift over 33 seconds. The amplitude threshold adapts to the actual 
signal activity regardless of timing inconsistencies. The main risk 
is that the threshold was chosen by visual inspection on one file, 
so it may not perfectly represent all sessions. I found support for 
envelope-based segmentation in EMG literature as a standard approach 
for rectified signals.

Source: Merletti R. Standards for Reporting EMG Data. 
International Society of Electrophysiology and Kinesiology, 1999.