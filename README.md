# Real-Time ECG and Multi-Sensor Health Monitoring System Using Integrated Hardware Components

## Overview

This project implements a real-time IoT Health Monitoring Dashboard that integrates environmental and physiological sensor data to assess health risks. The system combines:

- Real-time sensor data ingestion (via Firebase Realtime Database)
- Risk assessment using rule-based logic (Flask backend)
- A machine learning pipeline for multiclass health risk prediction
- An interactive web dashboard for visualization and simulation

The architecture demonstrates end-to-end integration of IoT data, backend processing, predictive modeling, and frontend visualization.

---

## System Architecture

The system consists of the following core components:

1. IoT Data Source (Firebase Realtime Database)
2. Flask Backend API
3. Risk Assessment Engine (Rule-Based)
4. Machine Learning Training Pipeline (Random Forest)
5. Interactive Web Dashboard (HTML + JavaScript + Chart.js)

### High-Level Data Flow

IoT Sensors  
→ Firebase Realtime Database  
→ Web Dashboard (Live Data Fetch)  
→ Flask API (/predict)  
→ Risk Classification  
→ Dashboard Display  

---

## Features

- Real-time monitoring of:
  - Temperature (°C)
  - Humidity (%)
  - Gas levels (MQ135)
  - Heart Rate (bpm)
  - ECG values
- Rule-based health risk classification
- Multiclass machine learning model training
- Interactive ECG visualization
- Simulation mode with manual parameter control
- Clean and structured dashboard layout
- REST API for prediction requests

---

## Backend: Flask Application (app.py)

The Flask server exposes two endpoints:

### 1. Home Route

```
/
```

Serves the static frontend (index.html).

### 2. Prediction Endpoint

```
POST /predict
```

Accepts JSON input:

```
{
  "temperature": float,
  "humidity": float,
  "mq135": float,
  "ecg": float,
  "heartbeat": float
}
```

Returns:

```
{
  "prediction": "Risk Label"
}
```

---

## Risk Classification Logic

The backend uses a deterministic rule-based function (`assess_risk`) that evaluates environmental and physiological conditions.

### Risk Categories

| Code | Label                         |
|------|------------------------------|
| 0    | Normal                       |
| 1    | Mild Environmental Risk      |
| 2    | Heat Stress Risk             |
| 3    | Abnormal ECG/Pulse           |
| 4    | Multiple Risk                |

### Threshold Logic

#### Temperature (°C)
- Extreme: >30°C or <5°C → Heat Stress Risk
- Outside 18–24°C → Environmental Risk

#### Humidity (%)
- <30% or >60% → Environmental Risk

#### Gas (MQ135)
- >100 → Environmental Risk

#### Heart Rate (bpm)
- <60 or >100 → ECG/Pulse Risk

#### ECG (ADC Value)
- <500 or >1500 → ECG/Pulse Risk

### Final Decision Hierarchy

1. Heat stress (highest priority)
2. Multiple risk (environment + ECG)
3. ECG/Pulse abnormality
4. Environmental risk
5. Normal

---

## Frontend: IoT Health Dashboard (index.html)

The dashboard provides:

### Real-Time Display Panel
- Live sensor readings
- Risk prediction label
- ECG waveform graph (Chart.js)

### Simulation Mode
- Toggle between:
  - Live Firebase data
  - Manual simulation
- Sliders for:
  - Temperature
  - Humidity
  - Gas
  - Heart Rate
  - ECG

When simulation is enabled:
- Firebase listener is disabled
- Values are controlled through sliders
- Risk is recalculated dynamically

### ECG Visualization

- Line graph with rolling 50-point buffer
- Smooth waveform simulation
- Real-time updates without animation delay

---

## Machine Learning Pipeline (train_model.py)

Although the backend currently uses rule-based logic, the project includes a supervised learning training pipeline.

### Dataset

- Multiclass health dataset (CSV format)
- Includes:
  - Environmental features
  - Physiological features
  - Risk label

### Training Steps

1. Load dataset
2. Separate features and labels
3. Stratified train-test split (80/20)
4. Train RandomForestClassifier
5. Evaluate using classification report
6. Save trained model as:

```
model/health_risk_predictor.joblib
```

### Model Details

- Algorithm: Random Forest
- Estimators: 100
- Random State: 42
- Stratified sampling to preserve class distribution

This design allows future integration of the ML model into the Flask prediction endpoint.

---

## Technologies Used

Backend:
- Python
- Flask
- Flask-CORS
- scikit-learn
- joblib
- pandas
- numpy

Frontend:
- HTML5
- CSS3
- JavaScript
- Chart.js
- Firebase Realtime Database

---

## Project Structure

```
project_root/
│
├── app.py
├── train_model.py
├── requirements.txt
├── model/
│   └── health_risk_predictor.joblib
├── static/
│   └── index.html
```

---

## Installation and Setup

### 1. Clone Repository

```
git clone <repository_url>
cd <project_directory>
```

### 2. Create Virtual Environment (Recommended)

```
python -m venv venv
venv\Scripts\activate   (Windows)
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

### 4. Run Flask Application

```
python app.py
```

The server runs at:

```
http://127.0.0.1:5000/
```

---

## Model Training (Optional)

If retraining the model:

1. Update dataset path inside `train_model.py`
2. Run:

```
python train_model.py
```

The trained model will be saved in the `model` directory.

---

## Design Strengths

- Modular backend architecture
- Clear separation of concerns (UI, API, ML)
- Real-time IoT data integration
- Expandable ML pipeline
- Deterministic fallback logic for safety-critical applications
- User-controlled simulation for testing edge cases

---

## Potential Improvements

- Integrate trained ML model directly into Flask `/predict`
- Add authentication and secure API access
- Deploy on cloud platform (AWS / Azure / GCP)
- Integrate real ECG signal hardware input
- Add alert notifications (Email/SMS)
- Add database logging for historical analysis

---

## Use Case Applications

- Smart healthcare monitoring systems
- Industrial worker safety monitoring
- Environmental health surveillance
- Remote patient monitoring systems
- Embedded IoT health platforms

---

## Conclusion

This project demonstrates a complete IoT-based health risk monitoring system integrating:

- Real-time sensor ingestion
- Backend risk classification
- Machine learning training pipeline
- Interactive dashboard visualization

The architecture is modular, scalable, and designed for extensibility toward production-grade IoT health monitoring solutions.