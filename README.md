# 🧬 DiabetesAI — Predictive Health Assessment System

[![Python Version](https://img.shields.io/badge/Python-3.9+-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django Version](https://img.shields.io/badge/Django-5.2+-green.svg?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![XGBoost](https://img.shields.io/badge/XGBoost-Classifier-orange.svg?style=for-the-badge&logo=xgboost&logoColor=white)](https://xgboost.readthedocs.io/)
[![License](https://img.shields.io/badge/License-MIT-purple.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

DiabetesAI is a machine learning-powered web application built using **Django** and **XGBoost**. The platform conducts real-time, non-invasive risk assessments by analyzing key metabolic and biometric indicators. Leveraging the **CDC's BRFSS (Behavioral Risk Factor Surveillance System) dataset**, the model predicts whether a patient presents a positive or negative risk profile for diabetes in under a minute.

---

## 🌟 Key Features

*   **⚡ Real-Time ML Inference**: Instant predictions powered by an XGBoost Classifier.
*   **📊 Dynamic Feature Engineering**: Automatically computes complex health indexes on-the-fly:
    *   **Comorbidity Score**: Cumulative presence of associated conditions (High BP, High Cholesterol, Stroke, Heart Disease).
    *   **Composite Health Score**: Combines general, physical, and mental health indicators.
    *   **Healthy Lifestyle Score**: Measures physical activity, diet (fruits/veggies), and low alcohol consumption.
*   **✨ Premium User Interface**: A modern dark-themed web interface with glassmorphism, glowing accents, vector-based medical SVG illustrations, and fully responsive layouts.
*   **🔒 Privacy-First Design**: Risk assessments are processed dynamically in-memory; no patient personal health information (PHI) is persisted.

---

## 🛠️ Technology Stack

*   **Backend Framework:** Django (Python 3)
*   **Machine Learning Libraries:** XGBoost, Scikit-learn, Pandas, NumPy
*   **Database:** SQLite (for Django administrative storage)
*   **Frontend Design:** Semantic HTML5, CSS3 Custom Properties (Vanilla CSS with dark-mode glassmorphism), SVG Animations

---

## 📂 Project Structure

```text
Diabetes-Prediction-System/
│
├── DiabetesPrediction/         # Core Django Project Directory
│   ├── settings.py             # Application Configuration & Asset Paths
│   ├── urls.py                 # URL Routing Configurations
│   ├── views.py                # ML Model Initialization and Risk Assessment Logic
│   └── ...
│
├── static/                     # Static assets (images, CSS styles)
│   └── DiabetesPrediction/
│       └── images/
│
├── templates/                  # Frontend HTML Views
│   ├── home.html               # Main Landing Page
│   └── predict.html            # Assessment Questionnaire & Results Page
│
├── db.sqlite3                  # Local SQLite Database
├── manage.py                   # Django CLI Entry Point
├── requirements.txt            # Python Dependencies
└── README.md                   # Project Documentation
```

---

## 🚀 Quick Start Guide

### 1. Prerequisites
Ensure you have **Python 3.9+** and **Git** installed on your system.

### 2. Clone the Repository
```bash
git clone https://github.com/Ginura1256/Diabetes-Prediction-System.git
cd Diabetes-Prediction-System
```

### 3. Create and Activate a Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure the Dataset
The machine learning model is trained dynamically using the **CDC Diabetes Health Indicators Dataset**. 

1. Download the dataset `dataset.csv` from [Kaggle - Diabetes Health Indicators Dataset](https://www.kaggle.com/datasets/alexteboul/diabetes-health-indicators-dataset).
2. Save the CSV file on your local machine.
3. Open `DiabetesPrediction/views.py` and modify the dataset load path on line 14 to match your local dataset location:
   ```python
   # Line 14 in DiabetesPrediction/views.py
   df = pd.read_csv(r"YOUR_LOCAL_PATH/dataset.csv", low_memory=False)
   ```

### 6. Run the Application
Start the Django development server:
```bash
python manage.py runserver
```
Navigate to `http://127.0.0.1:8000/` in your web browser to perform health assessments.

---

## 🧠 Model Specifications

The predictive framework utilizes a **Gradient Boosted Decision Tree (GBDT)** classifier via XGBoost:

| Parameter | Configuration |
| :--- | :--- |
| **Model Class** | `XGBClassifier` |
| **Objective** | `binary:logistic` |
| **Evaluation Metric** | `logloss` |
| **Features Analyzed** | High BP, High Cholesterol, BMI, General Health, Age, Comorbidity Score, Composite Health Score, Healthy Lifestyle Score, Sex |
| **Target Variable** | `Diabetes_binary` (0 = Negative, 1 = Positive) |

---

## ⚠️ Medical Disclaimer
This application is designed **for informational purposes only** as a proof of concept. The predictive outputs generated by the machine learning model are not a substitute for professional medical advice, diagnosis, or clinical treatment. Always consult a qualified health professional regarding any medical conditions.

---

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
