"""
Model Drift Detection - Detect performance degradation over time.

This module provides:
- Statistical drift detection for model predictions
- Feature distribution monitoring
- Early warning system for model decay
"""

from typing import Tuple, List, Optional, Dict
import numpy as np
from scipy import stats
from datetime import datetime
import json
from pathlib import Path


class DriftDetector:
    """
    Detect concept drift in model predictions.
    
    Uses Kolmogorov-Smirnov test to compare feature distributions
    between reference data (training) and current data.
    """
    
    def __init__(
        self,
        reference_data: np.ndarray,
        reference_labels: Optional[np.ndarray] = None,
        threshold: float = 0.05,
        window_size: int = 1000,
    ):
        """
        Initialize drift detector.
        
        Args:
            reference_data: Reference feature matrix (N x D)
            reference_labels: Reference labels (optional)
            threshold: P-value threshold for drift detection
            window_size: Sliding window size for streaming detection
        """
        self.reference_data = reference_data
        self.reference_labels = reference_labels
        self.threshold = threshold
        self.window_size = window_size
        
        # Compute reference statistics
        self.ref_mean = np.mean(reference_data, axis=0)
        self.ref_std = np.std(reference_data, axis=0)
        self.ref_min = np.min(reference_data, axis=0)
        self.ref_max = np.max(reference_data, axis=0)
        self.n_features = reference_data.shape[1]
        
        # Tracking for sliding window
        self.current_window: List[np.ndarray] = []
        self.n_samples_detected = 0
        self.n_drifts_detected = 0
    
    def detect_drift(self, current_data: np.ndarray) -> Tuple[bool, Dict]:
        """
        Detect drift between reference and current data.
        
        Args:
            current_data: Current feature matrix (N x D)
            
        Returns:
            (drift_detected, drift_info)
        """
        drift_info = {
            "drift_detected": False,
            "features": [],
            "n_samples_current": current_data.shape[0],
            "n_samples_reference": self.reference_data.shape[0],
            "timestamp": datetime.now().isoformat(),
        }
        
        drift_detected = False
        
        for i in range(self.n_features):
            # Kolmogorov-Smirnov test
            ks_stat, p_value = stats.ks_2samp(
                self.reference_data[:, i],
                current_data[:, i]
            )
            
            feature_drift = p_value < self.threshold
            
            drift_info["features"].append({
                "index": i,
                "ks_statistic": float(ks_stat),
                "p_value": float(p_value),
                "threshold": self.threshold,
                "drift": feature_drift,
                "reference_mean": float(self.ref_mean[i]),
                "reference_std": float(self.ref_std[i]),
                "current_mean": float(np.mean(current_data[:, i])),
                "current_std": float(np.std(current_data[:, i])),
            })
            
            if feature_drift:
                drift_detected = True
                self.n_drifts_detected += 1
        
        drift_info["drift_detected"] = drift_detected
        drift_info["n_features_drifted"] = sum(
            f["drift"] for f in drift_info["features"]
        )
        
        return drift_detected, drift_info
    
    def detect_label_drift(self, current_labels: np.ndarray) -> Tuple[bool, Dict]:
        """
        Detect drift in label distribution.
        
        Args:
            current_labels: Current labels
            
        Returns:
            (drift_detected, drift_info)
        """
        if self.reference_labels is None:
            return False, {"error": "No reference labels provided"}
        
        # Chi-square test for categorical labels
        unique_labels = np.unique(
            np.concatenate([self.reference_labels, current_labels])
        )
        
        ref_counts = np.array([
            np.sum(self.reference_labels == label) for label in unique_labels
        ])
        curr_counts = np.array([
            np.sum(current_labels == label) for label in unique_labels
        ])
        
        ref_probs = ref_counts / ref_counts.sum()
        curr_probs = curr_counts / curr_counts.sum()
        
        # KL divergence
        kl_div = np.sum(
            ref_probs * np.log(ref_probs / (curr_probs + 1e-10) + 1e-10)
        )
        
        drift_info = {
            "drift_detected": kl_div > 0.1,
            "kl_divergence": float(kl_div),
            "reference_distribution": ref_probs.tolist(),
            "current_distribution": curr_probs.tolist(),
            "unique_labels": unique_labels.tolist(),
            "timestamp": datetime.now().isoformat(),
        }
        
        return kl_div > 0.1, drift_info
    
    def record_prediction(
        self,
        features: np.ndarray,
        prediction: Optional[int] = None,
    ) -> Dict:
        """
        Record a prediction for streaming drift detection.
        
        Args:
            features: Feature vector (D,)
            prediction: Predicted label (optional)
            
        Returns:
            Drift info for this prediction
        """
        self.current_window.append(features)
        self.n_samples_detected += 1
        
        # Check if window is full
        if len(self.current_window) >= self.window_size:
            window_data = np.array(self.current_window)
            drift_detected, drift_info = self.detect_drift(window_data)
            
            self.current_window = []  # Reset window
            
            if drift_detected:
                self.n_drifts_detected += 1
                drift_info["window_drift"] = True
            
            return drift_info
        
        return {"window_full": False, "samples_in_window": len(self.current_window)}
    
    def get_summary(self) -> Dict:
        """Get drift detection summary."""
        return {
            "n_samples_detected": self.n_samples_detected,
            "n_drifts_detected": self.n_drifts_detected,
            "n_features": self.n_features,
            "reference_size": self.reference_data.shape[0],
            "window_size": self.window_size,
            "threshold": self.threshold,
        }
    
    def save_state(self, path: Path) -> None:
        """Save detector state to file."""
        state = {
            "n_samples_detected": self.n_samples_detected,
            "n_drifts_detected": self.n_drifts_detected,
            "window_size": self.window_size,
            "threshold": self.threshold,
            "current_window_size": len(self.current_window),
        }
        
        with open(path, "w") as f:
            json.dump(state, f, indent=2)


class PredictionDriftMonitor:
    """
    Monitor prediction drift over time with sliding window.
    
    Tracks:
    - Confidence score distribution
    - Prediction distribution
    - Error rate
    """
    
    def __init__(self, window_size: int = 1000, alert_threshold: float = 0.1):
        self.window_size = window_size
        self.alert_threshold = alert_threshold
        
        self.confidence_window: List[float] = []
        self.prediction_window: List[int] = []
        self.error_window: List[bool] = []
        
        self.total_predictions = 0
        self.total_errors = 0
    
    def record(
        self,
        confidence: float,
        predicted_label: int,
        actual_label: Optional[int] = None,
    ) -> Dict:
        """
        Record a prediction for drift monitoring.
        
        Args:
            confidence: Prediction confidence (0-1)
            predicted_label: Predicted class index
            actual_label: Actual class (if known)
            
        Returns:
            Drift info
        """
        self.confidence_window.append(confidence)
        self.prediction_window.append(predicted_label)
        self.total_predictions += 1
        
        if actual_label is not None:
            is_error = predicted_label != actual_label
            self.error_window.append(is_error)
            if is_error:
                self.total_errors += 1
        
        # Check window size
        if len(self.confidence_window) >= self.window_size:
            drift_info = self._compute_drift_stats()
            self.confidence_window = []
            self.prediction_window = []
            self.error_window = []
            return drift_info
        
        return {"window_full": False}
    
    def _compute_drift_stats(self) -> Dict:
        """Compute drift statistics from current window."""
        if len(self.confidence_window) < 10:
            return {"error": "Insufficient data for drift analysis"}
        
        # Compute confidence distribution metrics
        conf_array = np.array(self.confidence_window)
        pred_array = np.array(self.prediction_window)
        
        # Check for distribution shifts
        if len(self.confidence_window) >= self.window_size * 2:
            # Compare with previous window (simplified)
            confidence_mean = np.mean(conf_array)
            confidence_std = np.std(conf_array)
            
            drift_info = {
                "confidence_mean": float(confidence_mean),
                "confidence_std": float(confidence_std),
                "prediction_distribution": self._compute_pred_distribution(pred_array),
                "error_rate": (
                    sum(self.error_window) / len(self.error_window)
                    if self.error_window else 0
                ),
                "total_predictions": self.total_predictions,
                "total_errors": self.total_errors,
            }
            return drift_info
        
        return {
            "confidence_mean": float(np.mean(conf_array)),
            "confidence_std": float(np.std(conf_array)),
            "prediction_distribution": self._compute_pred_distribution(pred_array),
        }
    
    def _compute_pred_distribution(self, pred_array: np.ndarray) -> Dict:
        """Compute prediction distribution."""
        unique, counts = np.unique(pred_array, return_counts=True)
        total = len(pred_array)
        return {
            str(int(u)): {
                "count": int(c),
                "percentage": round(c / total * 100, 2)
            }
            for u, c in zip(unique, counts)
        }
    
    def get_summary(self) -> Dict:
        """Get overall summary."""
        return {
            "total_predictions": self.total_predictions,
            "total_errors": self.total_errors,
            "overall_error_rate": (
                self.total_errors / self.total_predictions
                if self.total_predictions > 0 else 0
            ),
            "window_size": self.window_size,
        }