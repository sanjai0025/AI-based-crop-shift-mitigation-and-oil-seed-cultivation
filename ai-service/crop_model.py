CROP_PROFILES = {
    'Groundnut': {
        'soil': ['sandy_loam', 'loam', 'sandy', 'red'],
        'rainfall': (400, 700), 'temp': (25, 35), 'ph': (5.5, 7.0),
        'water': ['medium', 'high'], 'profit': 'High', 'water_need': 'Medium', 'season': 'Kharif',
        'reason': 'Ideal for sandy loam soil with moderate rainfall and warm temperatures',
    },
    'Sunflower': {
        'soil': ['loam', 'clay', 'black', 'sandy_loam'],
        'rainfall': (300, 600), 'temp': (20, 30), 'ph': (6.0, 7.5),
        'water': ['low', 'medium'], 'profit': 'Medium', 'water_need': 'Low', 'season': 'Rabi/Kharif',
        'reason': 'Drought tolerant, suits moderate temperature and well-drained soils',
    },
    'Mustard': {
        'soil': ['loam', 'clay', 'silt', 'black'],
        'rainfall': (250, 500), 'temp': (10, 25), 'ph': (6.0, 8.0),
        'water': ['low', 'medium'], 'profit': 'Medium', 'water_need': 'Low', 'season': 'Rabi',
        'reason': 'Excellent for cooler temperatures and alkaline soils with low water requirement',
    },
    'Sesame': {
        'soil': ['sandy_loam', 'loam', 'red', 'sandy'],
        'rainfall': (300, 600), 'temp': (25, 40), 'ph': (5.5, 7.5),
        'water': ['low'], 'profit': 'High', 'water_need': 'Very Low', 'season': 'Kharif',
        'reason': 'Heat tolerant, minimal water requirement, high market value',
    },
    'Soybean': {
        'soil': ['loam', 'clay', 'black', 'silt'],
        'rainfall': (500, 900), 'temp': (20, 30), 'ph': (6.0, 7.0),
        'water': ['medium', 'high'], 'profit': 'Medium', 'water_need': 'Medium', 'season': 'Kharif',
        'reason': 'Nitrogen-fixing legume, good for clay and loam soils with adequate rainfall',
    },
}


class CropRecommendationModel:

    def _score(self, profile, soil_type, rainfall, temperature, ph, water_availability):
        score = 0

        # Soil (25 pts)
        if soil_type in profile['soil']:
            score += 25
        elif soil_type in ['loam', 'sandy_loam']:
            score += 10

        # Rainfall (20 pts)
        r_min, r_max = profile['rainfall']
        if r_min <= rainfall <= r_max:
            score += 20
        else:
            gap = max(0, r_min - rainfall) + max(0, rainfall - r_max)
            score += max(0, 20 - gap / 20)

        # Temperature (20 pts)
        t_min, t_max = profile['temp']
        if t_min <= temperature <= t_max:
            score += 20
        else:
            diff = min(abs(temperature - t_min), abs(temperature - t_max))
            score += max(0, 20 - diff * 2)

        # pH (15 pts)
        ph_min, ph_max = profile['ph']
        if ph_min <= ph <= ph_max:
            score += 15
        else:
            diff = min(abs(ph - ph_min), abs(ph - ph_max))
            score += max(0, 15 - diff * 5)

        # Water (20 pts)
        if water_availability in profile['water']:
            score += 20
        elif water_availability == 'high' and 'medium' in profile['water']:
            score += 12

        return min(100, round(score))

    def recommend(self, soil_type, rainfall, temperature, ph, water_availability, nitrogen, phosphorus, potassium):
        results = []
        for name, profile in CROP_PROFILES.items():
            score = self._score(profile, soil_type, rainfall, temperature, ph, water_availability)

            # Nutrient bonus (up to 5 pts)
            nutrient_score = min(5, round((nitrogen / 120 + phosphorus / 60 + potassium / 80) * 5 / 3))
            score = min(100, score + nutrient_score)

            results.append({
                'name': name,
                'score': score,
                'reason': profile['reason'],
                'profit': profile['profit'],
                'water': profile['water_need'],
                'season': profile['season'],
            })

        results.sort(key=lambda x: x['score'], reverse=True)

        return {
            'recommendations': results,
            'shiftWarning': results[0]['score'] < 70,
            'topCrop': results[0]['name'],
            'message': f"Best crop: {results[0]['name']} with {results[0]['score']}% suitability",
        }
