---
title: Diabetes Risk Predictor
emoji: 🏥
colorFrom: blue
colorTo: purple
sdk: streamlit
sdk_version: 1.28.1
app_file: app.py
pinned: false
---

# 🏥 Diabetes Risk Prediction App

An advanced AI-powered web application for predicting diabetes risk with user authentication and beautiful visualizations.

## ✨ Features

### 🔐 **User Authentication**
- Secure login/logout system
- User registration
- Password hashing with bcrypt

### 📊 **Prediction System**
- Real-time diabetes risk assessment
- Probability scores with confidence levels
- Personalized health recommendations

### 📈 **Data Visualization**
- Interactive risk meter gauge
- Prediction history tracking
- Trend analysis charts

### 💾 **Data Management**
- SQLite database for user data
- Secure prediction history storage
- User profile management

## 🚀 How to Use

1. **Register/Login** - Create an account or login
2. **Enter Health Parameters** - Fill in your health metrics
3. **Get Prediction** - Receive instant risk assessment
4. **View History** - Track your predictions over time

## 📁 Required Files

Make sure these files are uploaded:
- `app.py` - Main application
- `requirements.txt` - Dependencies
- `diabetes_model.pkl` - Trained ML model
- `scaler.pkl` - Feature scaler
- `feature_names.pkl` - Feature names
- `database.db` - Will be auto-created

## 🔧 Tech Stack

- **Frontend**: Streamlit
- **Backend**: Python, SQLite
- **ML**: Scikit-learn
- **Visualization**: Plotly
- **Authentication**: bcrypt

## 👥 User Roles

- **Guest**: Can view homepage only
- **Registered User**: Full access to prediction features
- **Admin**: Default account (admin/admin123)

## 📊 Health Parameters

The app uses 8 key parameters:
1. Pregnancies
2. Glucose Level
3. Blood Pressure
4. Skin Thickness
5. Insulin Level
6. BMI
7. Diabetes Pedigree Function
8. Age

## 🎯 Risk Categories

- **Low Risk** (<30%): Continue healthy lifestyle
- **Moderate Risk** (30-60%): Monitor and consult doctor
- **High Risk** (>60%): Immediate medical attention recommended

## 🔒 Security Features

- Password hashing
- SQL injection prevention
- Session management
- Data encryption

## 🌐 Public URL

Once deployed, your app will be available at:
`https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME`

---

*Note: This app is for educational purposes. Always consult healthcare professionals for medical advice.*