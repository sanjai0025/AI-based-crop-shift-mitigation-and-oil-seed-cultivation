from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import sys

# Force UTF-8 output on Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
from crop_model import CropRecommendationModel
from yield_model import YieldPredictionModel
from market_model import MarketPriceModel
from disease_model import DiseaseDetectionModel
from weather_service import WeatherService
from sustainability_model import SustainabilityModel

app = Flask(__name__)
app.config['JSON_AS_ASCII'] = False
CORS(app, origins=["http://localhost:3000"])

# Initialize models
crop_model = CropRecommendationModel()
yield_model = YieldPredictionModel()
market_model = MarketPriceModel()
disease_model = DiseaseDetectionModel()
weather_service = WeatherService()
sustainability_model = SustainabilityModel()


@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "healthy", "service": "CropShift AI"})


@app.route('/recommend', methods=['POST'])
def recommend_crop():
    data = request.get_json()
    try:
        result = crop_model.recommend(
            soil_type=data.get('soilType', 'loam'),
            rainfall=float(data.get('rainfall', 600)),
            temperature=float(data.get('temperature', 28)),
            ph=float(data.get('ph', 6.5)),
            water_availability=data.get('waterAvailability', 'medium'),
            nitrogen=float(data.get('nitrogen', 40)),
            phosphorus=float(data.get('phosphorus', 20)),
            potassium=float(data.get('potassium', 30)),
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route('/predict-yield', methods=['POST'])
def predict_yield():
    data = request.get_json()
    try:
        result = yield_model.predict(
            crop=data.get('crop', 'Groundnut'),
            area=float(data.get('area', 1)),
            season=data.get('season', 'kharif'),
            irrigation=data.get('irrigation', 'rainfed'),
            fertilizer=float(data.get('fertilizer', 60)),
            pesticide=float(data.get('pesticide', 1.0)),
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route('/detect-disease', methods=['POST'])
def detect_disease():
    if 'image' not in request.files:
        return jsonify({"error": "No image provided"}), 400
    try:
        image_file = request.files['image']
        result = disease_model.detect(image_file)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route('/market-prices', methods=['GET'])
def get_market_prices():
    return jsonify(market_model.get_current_prices())


@app.route('/predict-price', methods=['POST'])
def predict_price():
    data = request.get_json()
    try:
        result = market_model.predict_price(
            crop=data.get('crop', 'Groundnut'),
            months=int(data.get('months', 3)),
        )
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route('/weather', methods=['GET'])
def get_weather():
    location = request.args.get('location', 'Coimbatore')
    return jsonify(weather_service.get_weather(location))


@app.route('/sustainability', methods=['POST'])
def sustainability_score():
    data = request.get_json()
    try:
        result = sustainability_model.calculate(data)
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 400


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
