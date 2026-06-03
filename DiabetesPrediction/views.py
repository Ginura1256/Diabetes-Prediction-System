from django.shortcuts import render
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, roc_auc_score
from xgboost import XGBClassifier
from sklearn.model_selection import GridSearchCV
import numpy as np

def home(request):
    return render(request, 'home.html')
def predict(request):
    return render(request, 'predict.html')
def result(request):
    df = pd.read_csv(r"C:/Users/OSHADHA/Downloads/dataset.csv", low_memory=False)
    df['Diabetes_binary'] = pd.to_numeric(df['Diabetes_binary'], errors='coerce')
    df = df.dropna(subset=['Diabetes_binary'])
    df['Diabetes_binary'] = df['Diabetes_binary'].astype(int)

    # derive the same scores the prediction form expects
    df['HighChol'] = pd.to_numeric(df['HighChol'], errors='coerce')
    df['Comorbidity_Score'] = df[['HighBP', 'HighChol', 'Stroke', 'HeartDiseaseorAttack']].sum(axis=1)
    df['Composite_Health_Score'] = (
        df['GenHlth'].fillna(0)
        + (df['PhysHlth'].fillna(0) > 0).astype(int)
        + (df['MentHlth'].fillna(0) > 0).astype(int)
    )
    df['Healthy_Lifestyle_Score'] = (
        df['PhysActivity'].fillna(0)
        + df['Fruits'].fillna(0)
        + df['Veggies'].fillna(0)
        + (1 - df['HvyAlcoholConsump'].fillna(0)).clip(0, 1)
    )

    feature_cols = [
        'HighBP', 'HighChol', 'BMI', 'GenHlth', 'Age',
        'Comorbidity_Score', 'Composite_Health_Score',
        'Healthy_Lifestyle_Score', 'Sex'
    ]
    X = df[feature_cols].apply(pd.to_numeric, errors='coerce')
    y = df['Diabetes_binary']

    valid_rows = X.notna().all(axis=1)
    X = X.loc[valid_rows]
    y = y.loc[valid_rows]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = XGBClassifier(
        objective='binary:logistic',
        eval_metric='logloss',
        random_state=42
    )

    model.fit(X_train, y_train)
    
    val1 = float(request.GET['HighBP'])
    val2=float(request.GET['HighChol'])
    val3=float(request.GET['BMI'])
    val4=float(request.GET['GenHlth'])
    val5=float(request.GET['Age'])
    val6=float(request.GET['Comorbidity_Score'])
    val7=float(request.GET['Composite_Health_Score'])
    val8=float(request.GET['Healthy_Lifestyle_Score'])
    val9=float(request.GET['Sex'])

    pred = model.predict([[val1, val2, val3, val4, val5, val6, val7, val8, val9]])

    result1 = "Positive" if pred[0] == 1 else "Negative"

    return render(request, 'predict.html', {'result2': result1})