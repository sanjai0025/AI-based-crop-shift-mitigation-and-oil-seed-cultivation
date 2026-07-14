import requests
import os
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

DATAGOVIN_API_KEY = os.getenv('DATAGOVIN_API_KEY', '')

# Official MSP 2024-25 (Government of India — fixed reference values)
MSP_2024_25 = {
    'Groundnut': 6783,
    'Sunflower':  7280,
    'Mustard':    5650,
    'Sesame':     9267,
    'Soybean':    4892,
}

# Agmarknet commodity codes for data.gov.in API
COMMODITY_MAP = {
    'Groundnut': 'Groundnut',
    'Sunflower':  'Sunflower',
    'Mustard':    'Mustard',
    'Sesame':     'Sesamum(Sesame)',
    'Soybean':    'Soyabean',
}

# Seasonal trend per crop (monthly % change based on historical patterns)
SEASONAL_TRENDS = {
    'Groundnut': 0.006,
    'Sunflower':  0.004,
    'Mustard':    0.005,
    'Sesame':     0.008,
    'Soybean':    0.003,
}


def _fetch_live_price(commodity: str) -> dict | None:
    """Fetch from data.gov.in Agmarknet API using registered key."""
    if not DATAGOVIN_API_KEY:
        return None
    try:
        resp = requests.get(
            'https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070',
            params={
                'api-key':             DATAGOVIN_API_KEY,
                'format':              'json',
                'filters[commodity]':  commodity,
                'limit':               10,
                'sort[arrival_date]':  'desc',
            },
            timeout=8,
        )
        resp.raise_for_status()
        records = resp.json().get('records', [])
        if not records:
            return None

        # Pick record with highest modal_price as most representative
        best = max(records, key=lambda r: float(r.get('modal_price', 0) or 0))
        price = float(best.get('modal_price', 0))
        if price <= 0:
            return None

        return {
            'price':  round(price),
            'market': best.get('market', 'N/A'),
            'state':  best.get('state', ''),
            'date':   best.get('arrival_date', ''),
            'source': 'Agmarknet Live',
        }
    except Exception:
        return None


def _fetch_enam_price(commodity: str) -> dict | None:
    """Fallback: eNAM public API (no auth required)."""
    try:
        resp = requests.get(
            'https://enam.gov.in/web/Ajax_ctrl/trade_data_list',
            params={'language': 'en', 'stateName': '', 'apmcName': '', 'commodityName': commodity},
            timeout=8,
            headers={'User-Agent': 'Mozilla/5.0'},
        )
        data = resp.json()
        records = data.get('data', [])
        if not records:
            return None
        r = records[0]
        price = float(r.get('modalPrice', 0) or r.get('maxPrice', 0))
        if price <= 0:
            return None
        return {
            'price':  round(price),
            'market': r.get('apmcName', 'eNAM'),
            'state':  r.get('stateName', ''),
            'date':   r.get('tradedDate', datetime.now().strftime('%Y-%m-%d')),
            'source': 'eNAM Live',
        }
    except Exception:
        return None


class MarketPriceModel:

    def get_current_prices(self):
        prices = []
        for crop, commodity in COMMODITY_MAP.items():
            msp = MSP_2024_25[crop]

            # Try data.gov.in first, then eNAM, then MSP fallback
            live = _fetch_live_price(commodity) or _fetch_enam_price(commodity)

            if live and live['price'] > 0:
                change = round((live['price'] - msp) / msp * 100, 1)
                prices.append({
                    'name':    crop,
                    'price':   live['price'],
                    'msp':     msp,
                    'change':  change,
                    'market':  live['market'],
                    'state':   live['state'],
                    'date':    live['date'],
                    'unit':    'Quintal',
                    'source':  live['source'],
                })
            else:
                # Final fallback: MSP as reference price
                prices.append({
                    'name':    crop,
                    'price':   msp,
                    'msp':     msp,
                    'change':  0.0,
                    'market':  'MSP Reference',
                    'state':   '',
                    'date':    datetime.now().strftime('%Y-%m-%d'),
                    'unit':    'Quintal',
                    'source':  'MSP 2024-25 (Official GoI)',
                })

        return {
            'prices':      prices,
            'lastUpdated': datetime.now().strftime('%d %b %Y, %I:%M %p'),
        }

    def predict_price(self, crop: str, months: int):
        # Get current base price
        live = _fetch_live_price(COMMODITY_MAP.get(crop, crop)) or _fetch_enam_price(COMMODITY_MAP.get(crop, crop))
        msp  = MSP_2024_25.get(crop, 5000)
        base = live['price'] if live else msp

        monthly_trend = SEASONAL_TRENDS.get(crop, 0.004)
        predicted     = round(base * ((1 + monthly_trend) ** months))
        trend_label   = 'Bullish' if predicted > base else 'Bearish'
        confidence    = max(60, round(88 - months * 4))

        return {
            'crop':           crop,
            'currentPrice':   base,
            'predictedPrice': predicted,
            'months':         months,
            'trend':          trend_label,
            'confidence':     confidence,
            'priceChange':    predicted - base,
            'percentChange':  round((predicted - base) / base * 100, 1),
            'forecastDate':   (datetime.now() + timedelta(days=30 * months)).strftime('%b %Y'),
        }
