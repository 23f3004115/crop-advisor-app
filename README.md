# Crop Advisor App

AI-powered farming assistant with React Native mobile app and Python backend.

## Project Structure

```
crop-advisor-proto/
├── simple_server.py          # Python backend server
├── requirements.txt          # Python dependencies
├── backend/                  # FastAPI backend (alternative)
├── frontend/                 # React Native mobile app
├── ml/                       # AI/ML models
├── sample_inputs/           # Test data
├── Procfile                 # Heroku deployment
├── railway.json             # Railway deployment
└── docker-compose.yml       # Docker setup
```

## Features

- **Soil Analysis**: AI crop recommendations based on soil parameters
- **Pest Detection**: Camera-based pest identification
- **Weather Forecasting**: Location-based weather predictions
- **Market Prices**: Real-time crop price information
- **Multi-language Support**: Hindi, English, Tamil, Telugu
- **Voice Features**: Speech-to-text and text-to-speech

## Quick Start

### Backend
```bash
pip install -r requirements.txt
python simple_server.py
```

### Mobile App
```bash
cd frontend/expo-app
npm install
npx expo start
```

## Deployment

The app can be deployed to:
- Railway
- Render
- Heroku
- Vercel

Backend will be available at your deployment URL.
Update `frontend/expo-app/api-config.js` with the live backend URL.

## Build APK

```bash
cd frontend/expo-app
eas build --platform android
```
