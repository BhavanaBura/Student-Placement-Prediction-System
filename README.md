# 🎓 Student Placement Prediction System

## Overview

The Student Placement Prediction System is a Machine Learning project that predicts whether a student is likely to be placed based on academic performance, technical skills, internships, and certifications.

The project uses a Random Forest Classifier trained on a dataset containing 2000 student records and provides real-time predictions through a Flask web application.

---

## Features

* Placement prediction using Machine Learning
* Random Forest Classification
* Interactive Flask Web Application
* Feature Importance Visualization
* User-friendly Bootstrap Interface
* Real-time prediction results

---

## Dataset Features

The model is trained using the following features:

* CGPA
* Coding Skills
* DSA Score
* Aptitude Score
* Communication Skills
* Internships
* Certifications

Target Variable:

* Placement Status (0 = Not Placed, 1 = Placed)

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-Learn
* Flask
* Matplotlib
* Bootstrap 5

---

## Machine Learning Workflow

1. Data Preprocessing
2. Feature Selection
3. Train-Test Split
4. Logistic Regression Model
5. Random Forest Classifier
6. Model Evaluation
7. Feature Importance Analysis
8. Flask Deployment

---

## Project Structure

Student-Placement-Prediction-System

├── app.py

├── train_model.py

├── feature_importance.py

├── student_placement_synthetic.csv

├── model.pkl

├── requirements.txt

├── templates/

│ └── index.html

└── README.md

---

## Installation

Clone the repository:

git clone <repository-url>

Move into the project directory:

cd Student-Placement-Prediction-System

Install dependencies:

pip install -r requirements.txt

---

## Running the Project

Train the model:

python train_model.py

Generate feature importance graph:

python feature_importance.py

Start the Flask application:

python app.py

Open your browser:

http://127.0.0.1:5000

---

## Model Performance

* Logistic Regression Accuracy: (Add your result)
* Random Forest Accuracy: (Add your result)

---

## Screenshots

### Home Page

<img width="1912" height="954" alt="image" src="https://github.com/user-attachments/assets/8983edfb-2a97-4930-979c-ecf50deb816b" />


### Prediction Result

<img width="1919" height="808" alt="image" src="https://github.com/user-attachments/assets/27efca0c-99a2-4c06-a2aa-16a3d2f0fe83" />

<img width="1916" height="867" alt="image" src="https://github.com/user-attachments/assets/3b468479-6d75-4f31-8b3f-09f174bcc3ca" />


### Feature Importance Graph

<img width="1369" height="583" alt="image" src="https://github.com/user-attachments/assets/cc607fae-63b0-4663-844d-c6662c81e810" />


---

## Future Enhancements

* Salary Package Prediction
* Deployment on Render
* User Authentication
* Model Comparison Dashboard
* Advanced Visual Analytics

---
