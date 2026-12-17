from flask import Flask, request, render_template
import pickle
import numpy as np
import os
from api import get_weather

app = Flask(__name__)

# Load the pre-trained machine learning model
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'model.pkl')

with open(MODEL_PATH, 'rb') as file:
    model = pickle.load(file)

@app.route('/')
def home():
    # Renders the initial form
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        
        
        # Retrieve form data submitted by the user
        try:
            location = request.form['location']
            weather_data = get_weather(location)
        
            n = float(request.form['N'])
            p = float(request.form['P'])
            k = float(request.form['K'])
            ph = float(request.form['ph'])
            
            temp = float(weather_data['temperature'])
            humidity = float(weather_data['humidity'])
            rainfall = float(weather_data['rainfall'])
            
            # Format inputs as a 2D array for the scikit-learn model
            features = np.array([[n, p, k, temp, humidity, ph, rainfall]])
            
            # Predict the crop using the model
            prediction = model.predict(features)
            recommended_crop = prediction[0]
            
            # Re-render the template with the prediction result
            return render_template('index.html', prediction=recommended_crop)
            
        except Exception as e:
            return render_template('index.html', prediction=f"Error processing input: {str(e)}")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))