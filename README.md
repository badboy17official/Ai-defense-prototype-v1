# AI Cyber Defense Project Documentation

## Overview
This project provides an API for network threat detection using machine learning and deep learning models. It supports both Isolation Forest and Autoencoder-based anomaly detection.

## Features
- FastAPI-based REST API for threat analysis
- Supports single and batch log analysis
- Switch between Isolation Forest and Autoencoder models
- Retrain, save, and load models via API endpoints
- Sample data and training scripts included

## Usage
### Install dependencies
```
pip install -r requirements.txt
```

### Run the API
```
python main.py
```

### Train and evaluate models
```
python train_model.py --model isolation_forest
python train_model.py --model autoencoder
```

### API Endpoints
- `/analyze` : Analyze a single log
- `/analyze/batch` : Analyze multiple logs
- `/model/select` : Switch model type (`isolation_forest` or `autoencoder`)
- `/model/retrain` : Retrain model with new data
- `/model/save` : Save model to disk
- `/model/load` : Load model from disk
- `/stats` : Get model and API status
- `/health` : Health check

## Data Format
Each log entry should include:
- `packet_count` (int)
- `port` (int)
- `duration` (float)
- `byte_rate` (float)
- `unusual_payload` (int, 0 or 1)
- `source_ip` (str, optional)
- `dest_ip` (str, optional)

## Extending
- Add more features to log entries for improved detection
- Integrate with real network data sources
- Tune autoencoder threshold for your environment

## Authors
- Project improved by GitHub Copilot (GPT-4.1)
