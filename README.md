# 🌿 CropShift AI — Oilseed Cultivation Platform

An AI-powered platform to help farmers make smarter decisions about oilseed cultivation using machine learning, weather data, and market intelligence.

---

## 🚀 Features

| Feature | Description |
|---|---|
| 🌱 Crop Recommendation | AI suggests best oilseed crop based on soil, climate, and water |
| 📊 Yield Prediction | ML model predicts expected yield and revenue |
| 🔬 Disease Detection | Upload leaf image for AI disease diagnosis |
| 🌤️ Weather Forecast | 7-day forecast with farming activity calendar |
| 💰 Market Prices | Live prices + AI price forecasting |
| 🏛️ Govt. Schemes | PM-KISAN, PMFBY, NMOOP and more |
| ♻️ Sustainability Score | Rate your farming practices |

---

## 🛠️ Tech Stack

- **Frontend**: React.js, Recharts, React Router
- **Backend**: Spring Boot 3 (Java 17), JWT Auth, Spring Security
- **AI Service**: Python Flask, Scikit-learn
- **Database**: MySQL 8

---

## ⚡ Quick Start

### Prerequisites
- Node.js 18+
- Java 17+
- Python 3.10+
- MySQL 8+
- Maven 3.8+

### 1. Database Setup
```sql
mysql -u root -p < database/schema.sql
```

### 2. Configure Backend
Edit `backend/src/main/resources/application.properties`:
```properties
spring.datasource.password=YOUR_MYSQL_PASSWORD
```

### 3. Start All Services (Windows)
```bat
start.bat
```

### Or start individually:

**AI Service:**
```bash
cd ai-service
pip install -r requirements.txt
python app.py
```

**Backend:**
```bash
cd backend
mvn spring-boot:run
```

**Frontend:**
```bash
cd frontend
npm install
npm start
```

---

## 🌐 URLs

| Service | URL |
|---|---|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8080/api |
| AI Service | http://localhost:5000 |

---

## 🔑 Demo Login

```
Email:    demo@cropshift.com
Password: farmer123
```
Or register a new account — any email/password works in demo mode.

---

## 📁 Project Structure

```
├── frontend/          # React.js UI
│   └── src/
│       ├── pages/     # Dashboard, CropRecommendation, YieldPrediction, etc.
│       ├── components/ # Layout, Sidebar
│       └── services/  # API calls
├── backend/           # Spring Boot REST API
│   └── src/main/java/com/cropshift/
│       ├── controller/ # Auth, Farmer, Schemes
│       ├── model/      # JPA Entities
│       ├── repository/ # Spring Data JPA
│       └── config/     # JWT, Security
├── ai-service/        # Python Flask ML Service
│   ├── app.py         # Main Flask app
│   ├── crop_model.py  # Crop recommendation
│   ├── yield_model.py # Yield prediction
│   ├── market_model.py # Price prediction
│   ├── disease_model.py # Disease detection
│   ├── weather_service.py # Weather data
│   └── sustainability_model.py # Sustainability scoring
└── database/
    └── schema.sql     # MySQL schema + seed data
```

---

## 🔌 API Endpoints

### Backend (Spring Boot)
| Method | Endpoint | Description |
|---|---|---|
| POST | /api/auth/register | Register farmer |
| POST | /api/auth/login | Login |
| GET | /api/farmer/profile | Get profile |
| PUT | /api/farmer/profile | Update profile |
| GET | /api/schemes | Get govt schemes |

### AI Service (Python)
| Method | Endpoint | Description |
|---|---|---|
| POST | /recommend | Crop recommendation |
| POST | /predict-yield | Yield prediction |
| POST | /detect-disease | Disease detection |
| GET | /market-prices | Current prices |
| POST | /predict-price | Price forecast |
| GET | /weather?location= | Weather data |
| POST | /sustainability | Sustainability score |

---

## 🔮 Future Enhancements

- Voice assistant in Tamil and regional languages
- Satellite image analysis via AWS SageMaker
- IoT soil moisture sensor integration
- Mobile app (React Native)
- Multilingual support (Tamil, Hindi, Telugu)
- Real weather API (OpenWeatherMap / IMD)
- Real market price API (Agmarknet)

---

## 📄 License

MIT License — Free to use and modify.
