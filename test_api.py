#!/usr/bin/env python3
"""
Simple test script for the Threat Detection API
"""
import requests
import json

API_URL = "http://127.0.0.1:8000"

def test_health():
    """Test health endpoint"""
    print("=== Testing Health Endpoint ===")
    response = requests.get(f"{API_URL}/health")
    print(json.dumps(response.json(), indent=2))
    print()

def test_normal_traffic():
    """Test with normal network traffic"""
    print("=== Testing Normal Traffic ===")
    log = {
        "packet_count": 100,
        "port": 443,
        "duration": 5.2,
        "byte_rate": 1200,
        "unusual_payload": 0,
        "source_ip": "192.168.1.50",
        "dest_ip": "8.8.8.8"
    }
    response = requests.post(f"{API_URL}/analyze", json=log)
    result = response.json()
    print(f"Input: {json.dumps(log, indent=2)}")
    print(f"Result: {json.dumps(result, indent=2)}")
    print()

def test_suspicious_traffic():
    """Test with suspicious network traffic"""
    print("=== Testing Suspicious Traffic ===")
    log = {
        "packet_count": 15000,
        "port": 31337,
        "duration": 200.5,
        "byte_rate": 75000,
        "unusual_payload": 1,
        "source_ip": "192.168.1.100",
        "dest_ip": "10.0.0.5"
    }
    response = requests.post(f"{API_URL}/analyze", json=log)
    result = response.json()
    print(f"Input: {json.dumps(log, indent=2)}")
    print(f"Result: {json.dumps(result, indent=2)}")
    print()

def test_batch():
    """Test batch analysis"""
    print("=== Testing Batch Analysis ===")
    logs = {
        "logs": [
            {"packet_count": 100, "port": 80, "duration": 5, "byte_rate": 1000, "unusual_payload": 0},
            {"packet_count": 10000, "port": 65535, "duration": 120, "byte_rate": 50000, "unusual_payload": 1},
            {"packet_count": 150, "port": 22, "duration": 8, "byte_rate": 1500, "unusual_payload": 0}
        ]
    }
    response = requests.post(f"{API_URL}/analyze/batch", json=logs)
    result = response.json()
    print(f"Analyzed: {result['total_analyzed']} logs")
    print(f"Threats detected: {result['threats_detected']}")
    for i, pred in enumerate(result['predictions']):
        print(f"Log {i+1}: {'THREAT' if pred['is_threat'] else 'SAFE'} - {pred['severity']} - Score: {pred['threat_score']:.3f}")
    print()

if __name__ == "__main__":
    print("AI Cyber Defense - API Test Script\n")
    try:
        test_health()
        test_normal_traffic()
        test_suspicious_traffic()
        test_batch()
        print("✓ All tests completed successfully!")
    except requests.exceptions.ConnectionError:
        print("✗ Error: Could not connect to API. Make sure it's running on http://127.0.0.1:8000")
    except Exception as e:
        print(f"✗ Error: {e}")
