from flask import Flask, render_template, request, jsonify
import numpy as np
import pickle
import os

app = Flask(__name__)

# Load models
def load_models():
    try:
        heart_disease_model = pickle.load(open('heart_disease_model.pkl', 'rb'))
        parkinsons_model = pickle.load(open('parkinsons_model.pkl', 'rb'))
        diabetes_model = pickle.load(open('diabetes_model (1).pkl', 'rb'))
        return heart_disease_model, parkinsons_model, diabetes_model
    except Exception as e:
        print(f"Error loading models: {e}")
        return None, None, None

heart_disease_model, parkinsons_model, diabetes_model = load_models()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/heart')
def heart_disease():
    return render_template('heart.html')

@app.route('/parkinsons')
def parkinsons():
    return render_template('parkinsons.html')

@app.route('/diabetes')
def diabetes():
    return render_template('diabetes.html')

@app.route('/predict/heart', methods=['POST'])
def predict_heart():
    try:
        # Handle both JSON and form data
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict()
            
        # Convert string values to appropriate types
        input_data = [
            float(data['age']), int(data['sex']), int(data['cp']), float(data['trestbps']),
            float(data['chol']), int(data['fbs']), int(data['restecg']), float(data['thalach']),
            int(data['exang']), float(data['oldpeak']), int(data['slope']), int(data['ca']), int(data['thal'])
        ]
        
        if heart_disease_model is None:
            return jsonify({'error': 'Heart disease model not loaded'}), 500
            
        input_array = np.array(input_data).reshape(1, -1)
        prediction = heart_disease_model.predict(input_array)[0]
        
        # Handle models with and without probability estimation
        try:
            probability = heart_disease_model.predict_proba(input_array)[0]
            prob_value = float(max(probability))
        except AttributeError:
            # Model doesn't support probability estimation
            prob_value = 1.0 if prediction == 1 else 0.0
        
        return jsonify({
            'prediction': int(prediction),
            'probability': prob_value,
            'risk_level': 'High Risk' if prediction == 1 else 'Low Risk'
        })
    except Exception as e:
        print(f"Heart prediction error: {e}")
        return jsonify({'error': f'Heart prediction failed: {str(e)}'}), 500

@app.route('/predict/parkinsons', methods=['POST'])
def predict_parkinsons():
    try:
        # Handle both JSON and form data
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict()
            
        # Convert string values to appropriate types
        input_data = [
            float(data['fo']), float(data['fhi']), float(data['flo']), float(data['jitter']),
            float(data['shimmer']), float(data['rap']), float(data['ppq']), float(data['ddd']),
            float(data['nhr']), float(data['hnr']), float(data['rpde']), float(data['dfa']),
            float(data['spread1']), float(data['spread2']), float(data['d2']), float(data['ppe'])
        ]
        
        if parkinsons_model is None:
            return jsonify({'error': 'Parkinsons model not loaded'}), 500
            
        input_array = np.array(input_data).reshape(1, -1)
        prediction = parkinsons_model.predict(input_array)[0]
        
        # Handle models with and without probability estimation
        try:
            probability = parkinsons_model.predict_proba(input_array)[0]
            prob_value = float(max(probability))
        except AttributeError:
            # Model doesn't support probability estimation
            prob_value = 1.0 if prediction == 1 else 0.0
        
        return jsonify({
            'prediction': int(prediction),
            'probability': prob_value,
            'risk_level': 'Positive' if prediction == 1 else 'Negative'
        })
    except Exception as e:
        print(f"Parkinsons prediction error: {e}")
        return jsonify({'error': f'Parkinsons prediction failed: {str(e)}'}), 500

@app.route('/predict/diabetes', methods=['POST'])
def predict_diabetes():
    try:
        # Handle both JSON and form data
        if request.is_json:
            data = request.json
        else:
            data = request.form.to_dict()
            
        # Convert string values to appropriate types
        input_data = [
            int(data['pregnancies']), float(data['glucose']), float(data['bp']), float(data['skinthickness']),
            float(data['insulin']), float(data['bmi']), float(data['dpf']), int(data['age'])
        ]
        
        if diabetes_model is None:
            return jsonify({'error': 'Diabetes model not loaded'}), 500
            
        input_array = np.array(input_data).reshape(1, -1)
        prediction = diabetes_model.predict(input_array)[0]
        
        # Handle models with and without probability estimation
        try:
            probability = diabetes_model.predict_proba(input_array)[0]
            prob_value = float(max(probability))
        except AttributeError:
            # Model doesn't support probability estimation
            prob_value = 1.0 if prediction == 1 else 0.0
        
        return jsonify({
            'prediction': int(prediction),
            'probability': prob_value,
            'risk_level': 'High Risk' if prediction == 1 else 'Low Risk'
        })
    except Exception as e:
        print(f"Diabetes prediction error: {e}")
        return jsonify({'error': f'Diabetes prediction failed: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)