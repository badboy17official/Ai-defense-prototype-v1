"""
Model training and evaluation script for threat detection.
Supports Isolation Forest and Autoencoder models.
"""

import argparse
import numpy as np
import torch
from threat_detector import ThreatDetector, SAMPLE_LOGS
from data_utils import load_unsw_nb15

def generate_synthetic_data(n_normal=100, n_anomaly=10):
	import random
	logs = []
	# Normal logs
	for _ in range(n_normal):
		logs.append({
			'packet_count': random.randint(50, 200),
			'port': random.choice([80, 443, 22, 53, 3306, 8080]),
			'duration': round(random.uniform(1, 10), 2),
			'byte_rate': random.randint(500, 2000),
			'unusual_payload': 0
		})
	# Anomalous logs
	for _ in range(n_anomaly):
		logs.append({
			'packet_count': random.randint(5000, 20000),
			'port': random.randint(1024, 65535),
			'duration': round(random.uniform(30, 300), 2),
			'byte_rate': random.randint(10000, 100000),
			'unusual_payload': 1
		})
	return logs

def load_sample_data(use_unsw=False, use_synthetic=False):
	if use_unsw:
		X, y = load_unsw_nb15()
		logs = []
		for row in X:
			logs.append({
				'packet_count': int(row[0]),
				'port': int(row[1]) if len(row) > 1 else 0,
				'duration': float(row[2]) if len(row) > 2 else 0.0,
				'byte_rate': float(row[3]) if len(row) > 3 else 0.0,
				'unusual_payload': int(row[4]) if len(row) > 4 else 0
			})
		return logs
	elif use_synthetic:
		return generate_synthetic_data()
	else:
		return SAMPLE_LOGS


def train_and_evaluate(model_type: str = "isolation_forest", save_path: str = None, load_path: str = None, retrain: bool = False, use_unsw: bool = False, use_synthetic: bool = False):
	logs = load_sample_data(use_unsw=use_unsw, use_synthetic=use_synthetic)
	detector = ThreatDetector(contamination=0.05, model_type=model_type)
	if load_path:
		detector.load(load_path)
		print(f"[INFO] Loaded model from {load_path}")
		if retrain:
			detector.train(logs)
			print(f"[INFO] Retrained model on new data.")
	else:
		detector.train(logs)
		print(f"[INFO] Trained {model_type} model.")
	# Evaluate on training data
	correct = 0
	for log in logs:
		anomaly, score = detector.predict(log)
		is_actual_threat = log['unusual_payload'] == 1
		is_predicted_threat = anomaly == -1
		if is_actual_threat == is_predicted_threat:
			correct += 1
		print(f"Log: {log} | Predicted: {is_predicted_threat} | Score: {score:.3f}")
	accuracy = correct / len(logs)
	print(f"Accuracy: {accuracy:.2f}")
	if save_path:
		detector.save(save_path)
		print(f"[INFO] Model saved to {save_path}")

if __name__ == "__main__":
	parser = argparse.ArgumentParser(description="Train and evaluate threat detection model.")
	parser.add_argument('--model', choices=['isolation_forest', 'autoencoder'], default='isolation_forest', help='Model type to use')
	parser.add_argument('--save', type=str, help='Path to save trained model')
	parser.add_argument('--load', type=str, help='Path to load model')
	parser.add_argument('--retrain', action='store_true', help='Retrain loaded model on new data')
	parser.add_argument('--unsw', action='store_true', help='Use UNSW-NB15 dataset for training')
	parser.add_argument('--synthetic', action='store_true', help='Use synthetic dataset for training')
	args = parser.parse_args()
	train_and_evaluate(args.model, save_path=args.save, load_path=args.load, retrain=args.retrain, use_unsw=args.unsw, use_synthetic=args.synthetic)
