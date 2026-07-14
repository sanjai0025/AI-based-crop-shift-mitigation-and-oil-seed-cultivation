from market_model import MSP_2024_25

# Agronomic base yields (tonnes/acre) — from ICAR published data
BASE_YIELDS = {
    'Groundnut': 0.90, 'Sunflower': 0.65, 'Mustard': 0.75, 'Sesame': 0.30, 'Soybean': 0.60,
}

IRRIGATION_FACTOR = {'drip': 1.20, 'sprinkler': 1.12, 'flood': 0.98, 'rainfed': 0.80}
SEASON_FACTOR     = {'kharif': 1.00, 'rabi': 1.08, 'zaid': 0.88}


class YieldPredictionModel:

    def predict(self, crop, area, season, irrigation, fertilizer, pesticide):
        base = BASE_YIELDS.get(crop, 0.70)

        irr_f    = IRRIGATION_FACTOR.get(irrigation, 1.0)
        season_f = SEASON_FACTOR.get(season, 1.0)

        # Fertilizer: diminishing returns curve
        fert_f = 1 + min(0.30, (fertilizer ** 0.5) / 40)

        # Pesticide: small positive effect
        pest_f = 1 + min(0.08, pesticide / 25)

        yield_per_acre = base * irr_f * season_f * fert_f * pest_f
        total_yield    = round(yield_per_acre * area, 2)

        # Confidence: higher when more inputs provided
        confidence = 75
        if irrigation != '':  confidence += 5
        if season != '':      confidence += 4
        if fertilizer > 0:    confidence += 4
        if pesticide > 0:     confidence += 2

        price_per_tonne = MSP_2024_25.get(crop, 5000) * 10  # MSP is per quintal, 1T = 10 quintals
        revenue         = round(total_yield * price_per_tonne)
        cost_estimate   = round(area * 18000)

        return {
            'predicted':      total_yield,
            'yieldPerAcre':   round(yield_per_acre, 2),
            'min':            round(total_yield * 0.82, 2),
            'max':            round(total_yield * 1.18, 2),
            'revenue':        revenue,
            'costEstimate':   cost_estimate,
            'profit':         revenue - cost_estimate,
            'confidence':     min(95, confidence),
            'crop':           crop,
            'area':           area,
        }
