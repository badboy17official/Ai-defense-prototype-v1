"""
FastAPI Threat Detection API
Analyzes network logs and security events for threats using machine learning.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
import uvicorn
from threat_detector import ThreatDetector, detector, SAMPLE_LOGS

# Initialize FastAPI app
app = FastAPI(
    title="Threat Detection API",
    description="AI-powered network threat detection using ML-based anomaly detection",
    version="1.0.0"
)


# Pydantic models for request/response validation
class LogEntry(BaseModel):
    """Network log entry for analysis."""
    packet_count: int = Field(..., ge=0, description="Number of packets")
    port: int = Field(..., ge=0, le=65535, description="Network port number")
    duration: float = Field(..., ge=0, description="Connection duration in seconds")
    byte_rate: float = Field(..., ge=0, description="Bytes per second")
    unusual_payload: int = Field(default=0, ge=0, le=1, description="Unusual payload flag (0 or 1)")
    source_ip: Optional[str] = Field(None, description="Source IP address")
    dest_ip: Optional[str] = Field(None, description="Destination IP address")


class ThreatPrediction(BaseModel):
    """Threat prediction result."""
    is_threat: bool
    threat_score: float = Field(..., ge=0, le=1, description="Threat confidence (0.0-1.0)")
    severity: str = Field(..., description="Threat severity level")
    packet_count: int
    port: int
    source_ip: Optional[str] = None
    dest_ip: Optional[str] = None


class BatchAnalysisRequest(BaseModel):
    """Request for batch threat analysis."""
    logs: List[LogEntry]


class BatchAnalysisResponse(BaseModel):
    """Response for batch analysis."""
    total_analyzed: int
    threats_detected: int
    predictions: List[ThreatPrediction]



# Health check endpoint
@app.get("/health", tags=["Health"])
async def health_check():
    """Check API health and status."""
    return {
        "status": "healthy",
        "detector_trained": detector.is_trained,
        "model_type": detector.model_type,
        "message": "Threat Detection API is running"
    }


# Single log analysis endpoint
@app.post("/analyze", response_model=ThreatPrediction, tags=["Detection"])
async def analyze_log(log: LogEntry):
    """
    Analyze a single network log entry for threats.
    
    Returns threat prediction with confidence score and severity level.
    """
    try:
        # Convert to dict for detector
        log_dict = log.dict()
        
        # Get prediction
        anomaly, threat_score = detector.predict(log_dict)
        is_threat = anomaly == -1
        
        # Calculate severity
        if threat_score >= 0.8:
            severity = "CRITICAL"
        elif threat_score >= 0.6:
            severity = "HIGH"
        elif threat_score >= 0.4:
            severity = "MEDIUM"
        elif threat_score >= 0.2:
            severity = "LOW"
        else:
            severity = "INFO"
        
        return ThreatPrediction(
            is_threat=is_threat,
            threat_score=threat_score,
            severity=severity,
            packet_count=log.packet_count,
            port=log.port,
            source_ip=log.source_ip,
            dest_ip=log.dest_ip
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error analyzing log: {str(e)}")


# Batch analysis endpoint
@app.post("/analyze/batch", response_model=BatchAnalysisResponse, tags=["Detection"])
async def analyze_batch(request: BatchAnalysisRequest):
    """
    Analyze multiple network log entries for threats.
    
    Returns batch analysis results with threat count and individual predictions.
    """
    try:
        predictions = []
        threats_count = 0
        
        for log in request.logs:
            log_dict = log.dict()
            anomaly, threat_score = detector.predict(log_dict)
            is_threat = anomaly == -1
            
            if is_threat:
                threats_count += 1
            
            # Calculate severity
            if threat_score >= 0.8:
                severity = "CRITICAL"
            elif threat_score >= 0.6:
                severity = "HIGH"
            elif threat_score >= 0.4:
                severity = "MEDIUM"
            elif threat_score >= 0.2:
                severity = "LOW"
            else:
                severity = "INFO"
            
            predictions.append(ThreatPrediction(
                is_threat=is_threat,
                threat_score=threat_score,
                severity=severity,
                packet_count=log.packet_count,
                port=log.port,
                source_ip=log.source_ip,
                dest_ip=log.dest_ip
            ))
        
        return BatchAnalysisResponse(
            total_analyzed=len(request.logs),
            threats_detected=threats_count,
            predictions=predictions
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error in batch analysis: {str(e)}")


# Statistics endpoint
@app.get("/stats", tags=["Info"])
async def get_stats():
    """Get API statistics and detector information."""
    return {
        "detector_trained": detector.is_trained,
        "feature_names": detector.feature_names,
        "contamination_rate": 0.05,
        "model_type": detector.model_type,
        "message": "Use /analyze or /analyze/batch endpoints for threat detection"
    }

# Endpoint to select model type
@app.post("/model/select", tags=["Model"])
async def select_model(model_type: str):
    global detector
    if model_type not in ["isolation_forest", "autoencoder"]:
        raise HTTPException(status_code=400, detail="Invalid model type")
    detector = ThreatDetector(contamination=0.05, model_type=model_type)
    try:
        detector.train(SAMPLE_LOGS)
    except Exception as e:
        return {"status": "error", "message": str(e)}
    return {"status": "success", "model_type": model_type}

# Endpoint to retrain model with new data
@app.post("/model/retrain", tags=["Model"])
async def retrain_model(request: BatchAnalysisRequest):
    try:
        logs = [log.dict() for log in request.logs]
        detector.train(logs)
        return {"status": "success", "trained_on": len(logs), "model_type": detector.model_type}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Retrain failed: {str(e)}")

# Endpoint to save model
@app.post("/model/save", tags=["Model"])
async def save_model(path: str):
    try:
        detector.save(path)
        return {"status": "success", "path": path}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Save failed: {str(e)}")

# Endpoint to load model
@app.post("/model/load", tags=["Model"])
async def load_model(path: str):
    try:
        detector.load(path)
        return {"status": "success", "path": path, "model_type": detector.model_type}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Load failed: {str(e)}")


# Root endpoint with welcome message
@app.get("/", tags=["Info"])
async def root():
    """Welcome endpoint with API documentation links."""
    return {
        "title": "Threat Detection API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "docs": "/docs",
            "openapi": "/openapi.json",
            "analyze_single": "/analyze",
            "analyze_batch": "/analyze/batch",
            "stats": "/stats"
        },
        "description": "AI-powered threat detection for network security"
    }


if __name__ == "__main__":
    print("[INFO] Starting Threat Detection API...")
    print("[INFO] API will be available at http://127.0.0.1:8000")
    print("[INFO] Interactive docs at http://127.0.0.1:8000/docs")
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
