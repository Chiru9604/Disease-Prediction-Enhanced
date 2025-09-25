# Disease Prediction Enhanced 🏥

A comprehensive machine learning-powered web application that predicts the likelihood of three major diseases: **Diabetes**, **Heart Disease**, and **Parkinson's Disease**. Built with Flask and scikit-learn, this application provides an intuitive interface for healthcare predictions.

## 🚀 Features

- **Multi-Disease Prediction**: Supports prediction for three critical health conditions
- **Interactive Web Interface**: User-friendly forms for each disease prediction
- **Real-time Results**: Instant prediction results with probability scores
- **Responsive Design**: Modern, mobile-friendly UI
- **Robust Error Handling**: Graceful handling of model limitations and edge cases

## 🛠️ Technologies Used

### Backend
- **Flask 2.3.3** - Web framework for Python
- **scikit-learn 1.3.0** - Machine learning library for model implementation
- **pandas 2.0.3** - Data manipulation and analysis
- **numpy 1.24.3** - Numerical computing
- **joblib 1.3.2** - Model serialization and loading

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with responsive design
- **JavaScript** - Interactive form handling and validation
- **Jinja2 3.1.2** - Template engine for dynamic content

### Development Tools
- **Git** - Version control
- **Python 3.11+** - Programming language
- **Virtual Environment** - Dependency isolation

## 📋 Disease Prediction Models

### 1. Diabetes Prediction
Predicts diabetes risk based on:
- Number of pregnancies
- Glucose level
- Blood pressure
- Skin thickness
- Insulin level
- BMI (Body Mass Index)
- Diabetes pedigree function
- Age

### 2. Heart Disease Prediction
Assesses cardiovascular risk using:
- Age and gender
- Chest pain type
- Resting blood pressure
- Cholesterol levels
- Fasting blood sugar
- ECG results
- Maximum heart rate
- Exercise-induced angina
- ST depression and slope

### 3. Parkinson's Disease Prediction
Evaluates neurological indicators including:
- Voice measurements (MDVP parameters)
- Jitter and shimmer values
- Noise-to-harmonics ratios
- Fundamental frequency variations
- Various vocal biomarkers

## 🔧 Installation & Setup

### Prerequisites
- Python 3.11 or higher
- pip (Python package installer)
- Git

### Step 1: Clone the Repository
```bash
git clone https://github.com/Chiru9604/Disease-Prediction-Enhanced.git
cd Disease-Prediction-Enhanced
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python flask_app.py
```

The application will be available at `http://localhost:5000`

## 📁 Project Structure

```
Disease-Prediction-Enhanced/
│
├── flask_app.py              # Main Flask application
├── app.py                    # Alternative entry point
├── requirements.txt          # Project dependencies
├── .gitignore               # Git ignore rules
│
├── models/                   # Pre-trained ML models
│   ├── diabetes_model (1).pkl
│   ├── heart_disease_model.pkl
│   └── parkinsons_model.pkl
│
├── templates/               # HTML templates
│   ├── base.html           # Base template
│   ├── index.html          # Home page
│   ├── diabetes.html       # Diabetes prediction form
│   ├── heart.html          # Heart disease prediction form
│   └── parkinsons.html     # Parkinson's prediction form
│
└── static/                 # Static assets
    ├── style.css          # Application styles
    └── script.js          # JavaScript functionality
```

## 🎯 Usage

1. **Navigate to Home Page**: Access the main dashboard at `http://localhost:5000`
2. **Select Prediction Type**: Choose from Diabetes, Heart Disease, or Parkinson's prediction
3. **Fill the Form**: Enter the required medical parameters
4. **Get Results**: Receive instant prediction with probability score
5. **Interpret Results**: Review the prediction outcome and confidence level

## 🔬 Model Information

- **Model Type**: Classification models trained on medical datasets
- **Algorithm**: Various scikit-learn algorithms optimized for each disease
- **Probability Handling**: Robust error handling for models with/without probability estimation
- **Validation**: Cross-validated models with performance metrics

## 🛡️ Error Handling

The application includes comprehensive error handling for:
- Invalid input data
- Model loading failures
- Probability estimation limitations
- Network connectivity issues
- Form validation errors

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request


## 🙏 Acknowledgments

- Medical datasets used for model training
- Flask community for excellent documentation
- scikit-learn contributors for robust ML algorithms
- Healthcare professionals for domain expertise validation


⚠️ **Disclaimer**: This application is for educational and research purposes only. It should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always consult with qualified healthcare providers for medical decisions.