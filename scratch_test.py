import numpy as np
from backend.app.quality.calibration import ConfidenceCalibrator

calibrator = ConfidenceCalibrator(min_calibration_samples=10)
logits = np.random.randn(20, 5)
labels = np.random.randint(0, 5, size=20)
calibrator.fit(logits, labels)
print("Fit successful!")
