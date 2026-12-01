# Rationale — Natalia

## Decision: Random Forest with class_weight=balanced

Our group chose Random Forest as our final model after comparing it 
against KNN and SVM using cross-validation on training sessions only. 
I support this decision because Random Forest reached 85.7% accuracy 
in cross-validation and 91.5% on the unseen test sessions, well above 
the 75% goal. The class_weight=balanced parameter was key — without it 
the model ignored rest windows because movement dominated the dataset. 
I found this confirmed in the scikit-learn documentation, which states 
that balanced weighting adjusts weights inversely proportional to class 
frequencies, helping the model learn minority classes more fairly.

Source: scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html