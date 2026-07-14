class SustainabilityModel:

    def calculate(self, data: dict) -> dict:
        irrigation  = data.get('irrigation', '')
        farming     = data.get('farming', '')
        rotation    = data.get('rotation', 'no')
        residue     = data.get('residue', '')
        insurance   = data.get('insurance', 'no')
        scheme      = data.get('scheme', 'no')

        # Water efficiency score
        water_score = {'drip': 95, 'sprinkler': 80, 'rainfed': 70, 'flood': 40}.get(irrigation, 50)

        # Soil, biodiversity, pest from farming type
        farming_map = {'organic': (90, 85, 90), 'integrated': (75, 70, 75), 'conventional': (55, 50, 50)}
        soil_score, biodiversity_score, pest_score = farming_map.get(farming, (50, 50, 50))

        # Rotation bonus
        if rotation == 'yes':
            soil_score        = min(100, soil_score + 10)
            biodiversity_score = min(100, biodiversity_score + 10)

        # Carbon footprint from residue management
        carbon_score = {'compost': 88, 'mulch': 78, 'incorporate': 65, 'burn': 15}.get(residue, 50)

        # Economic viability
        economic_score = 85 if (insurance == 'yes' and scheme == 'yes') \
                    else 70 if (insurance == 'yes' or scheme == 'yes') \
                    else 50

        scores = {
            'waterEfficiency':  water_score,
            'soilHealth':       soil_score,
            'biodiversity':     biodiversity_score,
            'carbonFootprint':  carbon_score,
            'economicViability': economic_score,
            'pestManagement':   pest_score,
        }

        overall = round(sum(scores.values()) / len(scores))
        grade   = 'A' if overall >= 80 else 'B' if overall >= 65 else 'C' if overall >= 50 else 'D'

        # Dynamic recommendations based on actual scores
        recs = []
        if water_score < 70:
            recs.append({'category': 'Water', 'impact': 'High',
                         'suggestion': 'Switch to drip irrigation — saves 40-60% water and boosts yield by 15-20%.'})
        if soil_score < 70:
            recs.append({'category': 'Soil', 'impact': 'High',
                         'suggestion': 'Add organic matter, practice crop rotation, and reduce chemical fertilizer use.'})
        if carbon_score < 50:
            recs.append({'category': 'Carbon', 'impact': 'Medium',
                         'suggestion': 'Stop burning crop residue. Compost or incorporate into soil to improve fertility.'})
        if insurance == 'no':
            recs.append({'category': 'Risk', 'impact': 'High',
                         'suggestion': 'Enroll in PMFBY crop insurance to protect against weather and pest losses.'})
        if scheme == 'no':
            recs.append({'category': 'Finance', 'impact': 'Medium',
                         'suggestion': 'Apply for PM-KISAN (₹6,000/yr) and NMOOP subsidy (up to ₹15,000/ha).'})
        if pest_score < 60:
            recs.append({'category': 'Pest', 'impact': 'Medium',
                         'suggestion': 'Adopt Integrated Pest Management (IPM) to reduce chemical use and costs.'})

        return {
            'overall':         overall,
            'grade':           grade,
            'scores':          scores,
            'recommendations': recs,
            'summary':         f'Your farm scores {overall}/100 for sustainability (Grade {grade})',
        }
