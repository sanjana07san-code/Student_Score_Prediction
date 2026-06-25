# 🎓 Student Score Prediction System

A Machine Learning and Flask-based web application that predicts a student's exam score using academic performance factors such as study hours, attendance, previous exam scores, assignments completed, and sleep hours. The application uses a **Linear Regression** model to provide accurate score predictions through a simple and user-friendly web interface.

---

## 📌 Project Overview

The Student Score Prediction System is designed to estimate a student's expected exam score based on academic and personal study-related factors. This project demonstrates the complete Machine Learning workflow, including data preprocessing, model training, evaluation, and deployment using Flask.

---

## 🚀 Features

- Predicts student exam scores instantly
- User-friendly and responsive interface
- Machine Learning-powered predictions
- Real-time score estimation
- Clean and professional web design
- Easy to use and beginner-friendly

---

## 🛠️ Technologies Used

### Programming Language
- Python

### Frontend
- HTML5
- CSS3

### Backend
- Flask

### Machine Learning
- Scikit-learn
- Pandas
- NumPy

### Model Serialization
- Joblib

---

## 📂 Project Structure

```text
Student_Score_Prediction/
│
├── app.py
├── train_model.py
├── student_scores.csv
├── model.pkl
├── requirements.txt
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   └── style.css
│
└── README.md
```

---

## 📊 Input Features

The prediction model uses the following inputs:

- Study Hours
- Attendance Percentage
- Previous Exam Score
- Assignments Completed
- Sleep Hours

---

## 🎯 Output

The application predicts the student's expected final examination score.

**Example Output**

```text
Predicted Student Score

86.45 Marks
```

---

## 🤖 Machine Learning Workflow

```text
Student Dataset
        │
        ▼
Data Preprocessing
        │
        ▼
Train-Test Split
        │
        ▼
Linear Regression Model
        │
        ▼
Model Evaluation
        │
        ▼
Save Trained Model
        │
        ▼
Flask Web Application
        │
        ▼
Student Score Prediction
```

---

## 📈 Machine Learning Algorithm

**Linear Regression**

Linear Regression is used to predict the student's exam score based on the relationship between input features and the target variable.

---

## 📏 Evaluation Metrics

The model is evaluated using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

---

## 💻 Installation

### Clone the Repository

```bash
git clone https://github.com/sanjana07san-code/Student_Score_Prediction.git
```

### Navigate to the Project Folder

```bash
cd Student_Score_Prediction
```

### Install Required Libraries

```bash
pip install -r requirements.txt
```

### Train the Model

```bash
python train_model.py
```

### Run the Flask Application

```bash
python app.py
```

---

## 🌐 Open in Browser

```text
http://127.0.0.1:5000
```

---

## 📚 Python Libraries

- Pandas
- NumPy
- Scikit-learn
- Flask
- Joblib

---

## 📌 Applications

- Schools
- Colleges
- Universities
- Coaching Centers
- Student Performance Analysis
- Educational Research

---

## ✅ Advantages

- Fast and accurate score prediction
- Easy-to-use web interface
- Beginner-friendly Machine Learning project
- Demonstrates end-to-end ML deployment
- Suitable for academic and portfolio purposes

---

## 🔮 Future Enhancements

- Student Login System
- Admin Dashboard
- Prediction History
- Data Visualization
- Performance Analytics
- AI-Based Study Recommendations
- PDF Report Generation

---

## 👨‍💻 Author

**Sanjana**

Bachelor of Computer Applications (BCA)

Python | Machine Learning | Flask | Web Development

---

## ⭐ Support

If you found this project helpful, please consider giving it a ⭐ on GitHub.

---

## 📄 License

This project is developed for educational and learning purposes.
