# Predictive Maintenance System (Production-Grade ML Project)

## Overview
This project is a full end-to-end machine learning system designed to predict hardware failures using sensor data. It simulates an industrial IoT environment and demonstrates production-level ML engineering practices.

## Problem Statement
Industrial machines generate continuous sensor data. Failures are costly and unpredictable. This system predicts failures before they happen using machine learning models trained on engineered sensor features.

## Key Features
- Synthetic industrial sensor data generation
- Feature engineering for predictive signals
- XGBoost-based failure prediction model
- Hyperparameter tuning for performance optimization
- REST API using FastAPI for real-time predictions
- MLflow tracking for experiment management
- Dockerized deployment
- CI/CD pipeline using GitHub Actions
- Unit testing with pytest
- R-based automated reporting system
- Streaming simulation for real-time data flow

## Tech Stack
- Python (Pandas, NumPy, Scikit-learn, XGBoost)
- FastAPI (REST API)
- MLflow (MLOps tracking)
- Docker (containerization)
- GitHub Actions (CI/CD)
- R (analytics & reporting)

## Project Architecture
- ML Pipeline: data → features → training → evaluation
- API Layer: real-time prediction service
- Monitoring: MLflow experiment tracking
- Simulation: streaming sensor data generator
- Reporting: automated R analytics

## How to Run Locally

### 1. Install dependencies
```bash
pip install -r requirements.txt
