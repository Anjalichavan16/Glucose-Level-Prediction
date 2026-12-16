# Glucose Level Prediction Using Linear Regression

## Project Overview

This project demonstrates a Machine Learning application using Linear Regression to predict a dataset value based on Exercise Hours.

The project includes a FastAPI backend for prediction and a Streamlit frontend for interactive visualization and user input.

## Live Demo

- **Streamlit Application:** https://glucose-level-prediction-cohjbhf26z3kcnb3lejswu.streamlit.app/
- **FastAPI API Documentation:** https://glucose-level-prediction.onrender.com/docs

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Linear Regression
- Joblib
- FastAPI
- Streamlit
- Requests
- Matplotlib / Streamlit Charts
- Git and GitHub

## Project Features

- Interactive Dashboard
- Dataset Visualization
- Dataset Preview and Statistical Summary
- Exercise Hours Input
- Real-time Prediction through FastAPI
- REST API using GET and POST methods
- Online Deployment

## Dataset Information

The sample dataset contains two columns:

| Exercise Hours | Glucose Level |
|---|---:|
| 0.5 | 190 |
| 1.0 | 180 |
| 1.5 | 172 |
| 2.0 | 165 |
| 2.5 | 158 |
| 3.0 | 150 |

## Project Structure

```text
Linear-Regression-Project/
│
├── main.py
├── app.py
├── linear_model.pkl
├── requirements.txt
└── README.md
```

## Installation and Execution

### 1. Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open Project Folder

```bash
cd Linear-Regression-Project
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run FastAPI Backend

```bash
uvicorn main:app --reload
```

API Documentation:

http://127.0.0.1:8000/docs

### 5. Run Streamlit Frontend

Open another terminal:

```bash
streamlit run app.py
```

Application URL:

http://localhost:8501

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API Status |
| GET | /predict | Prediction using query parameter |
| POST | /predict | Prediction using JSON body |

### Example POST Request

```json
{
  "hours": 2
}
```

### Example Response

```json
{
  "hours": 2,
  "predicted_glucose": 165.27
}
```

## Deployment

- Backend: Render
- Frontend: Streamlit Community Cloud
- Source Code: GitHub

## Disclaimer

This is an educational machine learning demonstration using a small sample dataset. The predicted values are not actual blood glucose measurements and must not be used for medical diagnosis or treatment.
