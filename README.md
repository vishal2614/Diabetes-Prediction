# 🩺 Diabetes Prediction using Logistic Regression

A Machine Learning project that predicts whether a patient is likely to have diabetes using **Logistic Regression**. This project includes Exploratory Data Analysis (EDA), data preprocessing, model building, evaluation, and deployment using **Streamlit**.

---

## 📌 Project Overview

The objective of this project is to build a binary classification model that predicts diabetes based on various medical attributes.

The project workflow includes:

- Exploratory Data Analysis (EDA)
- Data Preprocessing
- Feature Scaling
- Logistic Regression Model
- Model Evaluation
- Model Interpretation
- Streamlit Web Application Deployment

---

## 📂 Dataset

The dataset contains the following features:

| Feature | Description |
|---------|-------------|
| Pregnancies | Number of pregnancies |
| Glucose | Plasma glucose concentration |
| BloodPressure | Diastolic blood pressure (mm Hg) |
| SkinThickness | Triceps skin fold thickness (mm) |
| Insulin | 2-Hour serum insulin (mu U/ml) |
| BMI | Body Mass Index |
| DiabetesPedigreeFunction | Diabetes pedigree function |
| Age | Age of the patient |
| Outcome | Target Variable (0 = Non-Diabetic, 1 = Diabetic) |

---

# 📊 Exploratory Data Analysis (EDA)

The following analyses were performed:

- Dataset information
- Data types
- Summary statistics
- Missing value analysis
- Duplicate value detection
- Histograms
- Boxplots
- Pairplots
- Correlation Heatmap
- Class distribution analysis

---

# ⚙️ Data Preprocessing

The preprocessing steps include:

- Handling missing values
- Removing duplicate records
- Feature Scaling using StandardScaler
- Train-Test Split (80:20)

---

# 🤖 Model Building

A Logistic Regression classifier was trained using Scikit-Learn.

```python
from sklearn.linear_model import LogisticRegression
```

The model was trained using the scaled training data.

---

# 📈 Model Evaluation

The model was evaluated using:

- Accuracy
- Precision
- Recall
- F1 Score
- ROC-AUC Score
- Confusion Matrix
- ROC Curve

---

# 🔍 Feature Importance

The learned coefficients were analyzed to understand the contribution of each feature.

Important predictors include:

- Glucose
- BMI
- Pregnancies
- Diabetes Pedigree Function
- Age

---

# 🚀 Streamlit Deployment

A Streamlit application was created to allow users to enter patient information and predict diabetes risk.

The application:

- Accepts user input
- Applies StandardScaler
- Loads the trained Logistic Regression model
- Predicts Diabetes
- Displays Prediction Probability

Run the application using:

```bash
streamlit run app.py
```

---

# 📁 Project Structure

```
Diabetes-Prediction/
│
├── Logistic_Regression.ipynb
├── app.py
├── diabetes.csv
├── diabetes_model.pkl
├── scaler.pkl
├── requirements.txt
└── README.md
```

---

# 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- Joblib
- Streamlit

---

# 📦 Installation

Clone the repository

```bash
git clone https://github.com/vishal2614/Diabetes-Prediction.git
```

Move into the project directory

```bash
cd Diabetes-Prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run Streamlit

```bash
streamlit run app.py
```

---

# 📚 Machine Learning Workflow

1. Load Dataset
2. Perform EDA
3. Preprocess Data
4. Scale Features
5. Split Dataset
6. Train Logistic Regression Model
7. Evaluate Model
8. Save Model
9. Deploy with Streamlit

---

# 📌 Results

The Logistic Regression model successfully predicts whether a patient is diabetic based on the input medical parameters.

Evaluation metrics such as Accuracy, Precision, Recall, F1-Score, and ROC-AUC demonstrate the model's classification performance.

---

# 📖 Future Improvements

- Hyperparameter Tuning
- Cross Validation
- Feature Selection
- Deploy on Streamlit Community Cloud
- Compare with Random Forest, SVM, XGBoost, and KNN

---

# 👨‍💻 Author

**Vishal Kamble**

GitHub: https://github.com/vishal2614

---

## ⭐ If you found this project useful, consider giving it a star!
