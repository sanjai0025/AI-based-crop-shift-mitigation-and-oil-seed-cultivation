import requests
import os
from datetime import datetime
from dotenv import load_dotenv

# Loads WEATHER_API_KEY from ai-service/.env automatically
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

WEATHER_API_KEY = os.getenv('WEATHER_API_KEY', '')
BASE_URL = 'https://api.openweathermap.org/data/2.5'

WEATHER_ICONS = {
    'Clear': 'sunny', 'Clouds': 'cloudy', 'Rain': 'rainy', 'Drizzle': 'drizzle',
    'Thunderstorm': 'storm', 'Snow': 'snow', 'Mist': 'mist', 'Haze': 'haze', 'Fog': 'fog',
}


def _farming_advice(forecast_list):
    advice = []
    rain_days = [f for f in forecast_list[:3] if f['rain'] > 50]
    dry_days  = [f for f in forecast_list if f['rain'] < 20]

    if rain_days:
        advice.append({'type': 'warning', 'icon': 'warning',
                       'msg': f"Heavy rain expected in next {len(rain_days)} day(s) - avoid pesticide spraying"})
    if dry_days:
        days = ', '.join(d['day'] for d in dry_days[:3])
        advice.append({'type': 'success', 'icon': 'check',
                       'msg': f"Good dry conditions on {days} - suitable for sowing and spraying"})

    temps = [f['high'] for f in forecast_list]
    avg_temp = sum(temps) / len(temps)
    if avg_temp > 35:
        advice.append({'type': 'warning', 'icon': 'hot',
                       'msg': "High temperatures this week - irrigate early morning or evening"})
    elif avg_temp < 15:
        advice.append({'type': 'info', 'icon': 'info',
                       'msg': "Cool temperatures - ideal for Rabi crops like mustard"})
    else:
        advice.append({'type': 'info', 'icon': 'info',
                       'msg': "Moderate temperatures - good growing conditions for oilseed crops"})

    return advice


class WeatherService:

    def get_weather(self, location: str) -> dict:
        if not WEATHER_API_KEY:
            return {
                'error': (
                    'Weather API key missing. '
                    'Open ai-service/.env and set: WEATHER_API_KEY=your_key  '
                    'Get a free key at https://openweathermap.org/api'
                )
            }

        try:
            curr_resp = requests.get(
                f"{BASE_URL}/weather",
                params={'q': location, 'appid': WEATHER_API_KEY, 'units': 'metric'},
                timeout=6
            )
            curr_resp.raise_for_status()
            curr = curr_resp.json()

            fore_resp = requests.get(
                f"{BASE_URL}/forecast",
                params={'q': location, 'appid': WEATHER_API_KEY, 'units': 'metric'},
                timeout=6
            )
            fore_resp.raise_for_status()
            fore = fore_resp.json()

            main         = curr['main']
            wind         = curr['wind']
            weather_desc = curr['weather'][0]
            icon         = WEATHER_ICONS.get(weather_desc['main'], '🌤️')

            current = {
                'temp':       round(main['temp']),
                'feels':      round(main['feels_like']),
                'humidity':   main['humidity'],
                'wind':       round(wind.get('speed', 0) * 3.6),
                'desc':       weather_desc['description'].title(),
                'icon':       icon,
                'visibility': round(curr.get('visibility', 10000) / 1000),
                'pressure':   main['pressure'],
            }

            # Group 3-hour slots into daily forecast
            day_map    = {}
            day_names  = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
            today      = datetime.now().date()

            for item in fore['list']:
                dt   = datetime.fromtimestamp(item['dt'])
                date = dt.date()
                if date not in day_map:
                    day_map[date] = {'highs': [], 'lows': [], 'rain_probs': [], 'icons': [], 'descs': []}
                day_map[date]['highs'].append(item['main']['temp_max'])
                day_map[date]['lows'].append(item['main']['temp_min'])
                day_map[date]['rain_probs'].append(item.get('pop', 0) * 100)
                day_map[date]['icons'].append(WEATHER_ICONS.get(item['weather'][0]['main'], '⛅'))
                day_map[date]['descs'].append(item['weather'][0]['description'].title())

            forecast = []
            for date, vals in sorted(day_map.items())[:7]:
                label = 'Today' if date == today else day_names[date.weekday()]
                forecast.append({
                    'day':  label,
                    'icon': vals['icons'][len(vals['icons']) // 2],
                    'high': round(max(vals['highs'])),
                    'low':  round(min(vals['lows'])),
                    'rain': round(max(vals['rain_probs'])),
                    'desc': vals['descs'][0],
                })

            return {
                'location': f"{curr['name']}, {curr['sys']['country']}",
                'current':  current,
                'forecast': forecast,
                'advice':   _farming_advice(forecast),
            }

        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 401:
                return {'error': 'Invalid API key. Check WEATHER_API_KEY in ai-service/.env'}
            if e.response.status_code == 404:
                return {'error': f"Location '{location}' not found. Try a city name like 'Coimbatore' or 'Jaipur'."}
            return {'error': f"Weather API error: {e.response.status_code}"}
        except requests.exceptions.ConnectionError:
            return {'error': 'No internet connection. Cannot reach weather service.'}
        except Exception as e:
            return {'error': f"Unexpected error: {str(e)}"}
