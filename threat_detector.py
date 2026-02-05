"""
Threat Detection Module using ML-based anomaly detection.
Detects malicious network logs and security events.
"""

import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from typing import Dict, List, Tuple


class ThreatDetector:
    """Anomaly detection system using Isolation Forest."""
    def __init__(self, contamination: float = 0.1, model_type: str = "isolation_forest"):
        self.model_type = model_type
        self.feature_names = ['packet_count', 'port', 'duration', 'byte_rate', 'unusual_payload']
        self.is_trained = False
        self.scaler = StandardScaler()
        if model_type == "isolation_forest":
            self.detector = IsolationForest(
                contamination=contamination,
                random_state=42,
                n_estimators=100
            )
        else:
            raise ValueError("Only isolation_forest is supported")
    
    def extract_features(self, log_entry: Dict) -> np.ndarray:
        """
        Extract numerical features from a security log entry.
        
        Args:
            log_entry: Dictionary with keys like 'packet_count', 'port', 'duration', etc.
        
        Returns:
            Feature vector as numpy array
        """
        features = np.array([
            log_entry.get('packet_count', 0),
            log_entry.get('port', 0),
            log_entry.get('duration', 0),
            log_entry.get('byte_rate', 0),
            log_entry.get('unusual_payload', 0)
        ]).reshape(1, -1)
        return features
    
    def train(self, logs: List[Dict]) -> None:
        """
        Train the anomaly detector on historical log data.
        
        Args:
            logs: List of log entry dictionaries
        """
        if len(logs) < 2:
            raise ValueError("Need at least 2 log entries to train")
        
        X = np.vstack([self.extract_features(log) for log in logs])
        X_scaled = self.scaler.fit_transform(X)
        if self.model_type == "isolation_forest":
            self.detector.fit(X_scaled)
            self.is_trained = True
            print(f"[INFO] Trained Isolation Forest on {len(logs)} log entries")
    
    def predict(self, log_entry: Dict) -> Tuple[int, float]:
        """
        Predict if a log entry is anomalous/threatening.
        
        Args:
            log_entry: Single log entry dictionary
        
        Returns:
            Tuple of (anomaly_label, threat_score)
            - anomaly_label: -1 (anomalous/threat) or 1 (normal)
            - threat_score: Confidence score (0.0 to 1.0)
        """
        if not self.is_trained:
            raise RuntimeError("Model must be trained before prediction")
        
        features = self.extract_features(log_entry)
        X_scaled = self.scaler.transform(features)
        if self.model_type == "isolation_forest":
            anomaly = self.detector.predict(X_scaled)[0]
            score = self.detector.score_samples(X_scaled)[0]
            threat_score = 1.0 / (1.0 + np.exp(score))
        else:
            anomaly, threat_score = 1, 0.0
        return anomaly, threat_score
    
    def batch_predict(self, logs: List[Dict]) -> List[Dict]:
        """
        Predict threats for multiple log entries.
        
        Args:
            logs: List of log entry dictionaries
        
        Returns:
            List of predictions with threat scores
        """
        results = []
        for log in logs:
            anomaly, score = self.predict(log)
            results.append({
                'log': log,
                'is_threat': anomaly == -1,
                'threat_score': float(score),
                'severity': self._calculate_severity(score)
            })
        return results
    
    @staticmethod
    def _calculate_severity(threat_score: float) -> str:
        """Map threat score to severity level."""
        if threat_score >= 0.8:
            return "CRITICAL"
        elif threat_score >= 0.6:
            return "HIGH"
        elif threat_score >= 0.4:
            return "MEDIUM"
        elif threat_score >= 0.2:
            return "LOW"
        else:
            return "INFO"

    def save(self, path: str):
        """Save model to disk."""
        if self.model_type == "isolation_forest":
            import joblib
            joblib.dump({
                'model': self.detector,
                'scaler': self.scaler,
                'feature_names': self.feature_names
            }, path)
        print(f"[INFO] Saved {self.model_type} model to {path}")

    def load(self, path: str):
        """Load model from disk."""
        if self.model_type == "isolation_forest":
            import joblib
            obj = joblib.load(path)
            self.detector = obj['model']
            self.scaler.mean_ = obj['scaler'].mean_
            self.scaler.scale_ = obj['scaler'].scale_
            self.feature_names = obj['feature_names']
        self.is_trained = True
        print(f"[INFO] Loaded {self.model_type} model from {path}")


detector = ThreatDetector(contamination=0.05, model_type="isolation_forest")

# Sample training data for initialization
SAMPLE_LOGS = [
    {'packet_count': 100, 'port': 80, 'duration': 5, 'byte_rate': 1000, 'unusual_payload': 0},
    {'packet_count': 150, 'port': 443, 'duration': 8, 'byte_rate': 1500, 'unusual_payload': 0},
    {'packet_count': 50, 'port': 22, 'duration': 3, 'byte_rate': 500, 'unusual_payload': 0},
    {'packet_count': 200, 'port': 3306, 'duration': 10, 'byte_rate': 2000, 'unusual_payload': 0},
    {'packet_count': 80, 'port': 53, 'duration': 2, 'byte_rate': 800, 'unusual_payload': 0},
    {'packet_count': 10000, 'port': 65535, 'duration': 120, 'byte_rate': 50000, 'unusual_payload': 1},
    {'packet_count': 5000, 'port': 12345, 'duration': 60, 'byte_rate': 25000, 'unusual_payload': 1},
    {'packet_count': 120, 'port': 8080, 'duration': 6, 'byte_rate': 1200, 'unusual_payload': 0},
]

# Train on sample data on import
try:
    detector.train(SAMPLE_LOGS)
except Exception as e:
    print(f"[WARNING] Failed to train detector: {e}")
