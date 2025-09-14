#!/usr/bin/env python3
"""
Simple HTTP server for Crop Advisor API
Compatible with Python 3.8+ without external dependencies
"""

import json
import os
import random
from datetime import datetime, timedelta
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

class CropAdvisorHandler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        """Handle CORS preflight requests"""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_GET(self):
        """Handle GET requests"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        if path == '/':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {"message": "Crop Advisor API", "status": "running", "version": "1.0.0"}
            self.wfile.write(json.dumps(response).encode())
            
        elif path == '/health':
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {"status": "healthy", "timestamp": datetime.now().isoformat()}
            self.wfile.write(json.dumps(response).encode())
            
        else:
            self.send_response(404)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {"error": "Endpoint not found"}
            self.wfile.write(json.dumps(response).encode())

    def do_POST(self):
        """Handle POST requests"""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        
        # Read request body
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)
        
        try:
            request_data = json.loads(post_data.decode()) if post_data else {}
        except json.JSONDecodeError:
            self.send_response(400)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            response = {"error": "Invalid JSON"}
            self.wfile.write(json.dumps(response).encode())
            return

        if path == '/soil/analyze':
            self.handle_soil_analyze(request_data)
        elif path == '/pest/detect':
            self.handle_pest_detect(request_data)
        elif path == '/weather/forecast':
            self.handle_weather_forecast(request_data)
        elif path == '/market/prices':
            self.handle_market_prices(request_data)
        elif path == '/translate':
            self.handle_translate(request_data)
        elif path == '/voice/speech-to-text':
            self.handle_speech_to_text(request_data)
        elif path == '/voice/text-to-speech':
            self.handle_text_to_speech(request_data)
        elif path == '/feedback':
            self.handle_feedback(request_data)
        else:
            self.send_response(404)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            response = {"error": "Endpoint not found"}
            self.wfile.write(json.dumps(response).encode())

    def handle_soil_analyze(self, data):
        """Handle soil analysis request"""
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        # Mock soil analysis response
        crops = ['Rice', 'Wheat', 'Maize', 'Cotton', 'Sugarcane', 'Tomato', 'Potato']
        recommended_crops = random.sample(crops, 3)
        
        response = {
            "soil_health_score": round(random.uniform(65, 95), 1),
            "recommended_crops": [
                {
                    "crop": crop,
                    "suitability_score": round(random.uniform(70, 95), 1),
                    "expected_yield": f"{random.randint(3, 6)} tons/hectare"
                } for crop in recommended_crops
            ],
            "fertilizer_recommendations": {
                "nitrogen": f"{random.randint(40, 80)} kg/hectare",
                "phosphorus": f"{random.randint(20, 50)} kg/hectare", 
                "potassium": f"{random.randint(30, 60)} kg/hectare"
            },
            "soil_improvements": [
                "Add organic compost to improve soil structure",
                "Consider lime application if pH is below 6.0",
                "Ensure proper drainage during monsoon"
            ],
            "analysis_date": datetime.now().isoformat()
        }
        
        self.wfile.write(json.dumps(response).encode())

    def handle_pest_detect(self, data):
        """Handle pest detection request"""
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        diseases = ['bacterial_blight', 'brown_spot', 'leaf_blast', 'tungro', 'healthy']
        detected_disease = random.choice(diseases)
        
        response = {
            "detected_disease": detected_disease,
            "confidence": round(random.uniform(75, 95), 1),
            "severity": random.choice(['Low', 'Medium', 'High']),
            "treatment_recommendations": [
                "Apply copper-based fungicide spray",
                "Remove affected leaves and destroy them",
                "Improve field drainage"
            ],
            "prevention_tips": [
                "Maintain proper plant spacing",
                "Avoid overhead irrigation"
            ],
            "analysis_date": datetime.now().isoformat()
        }
        
        self.wfile.write(json.dumps(response).encode())

    def handle_weather_forecast(self, data):
        """Handle weather forecast request"""
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        # Generate 7-day forecast
        forecast = []
        base_date = datetime.now()
        
        for i in range(7):
            date = base_date + timedelta(days=i)
            forecast.append({
                "date": date.strftime("%Y-%m-%d"),
                "temperature_max": round(random.uniform(28, 35), 1),
                "temperature_min": round(random.uniform(20, 25), 1),
                "humidity": random.randint(60, 85),
                "rainfall": round(random.uniform(0, 15), 1),
                "wind_speed": round(random.uniform(5, 15), 1),
                "description": random.choice(['Sunny', 'Partly Cloudy', 'Cloudy', 'Rainy'])
            })
        
        response = {
            "current_weather": forecast[0],
            "forecast": forecast,
            "farming_recommendations": [
                "Good weather for field operations",
                "Consider irrigation if no rain expected"
            ],
            "alerts": []
        }
        
        self.wfile.write(json.dumps(response).encode())

    def handle_market_prices(self, data):
        """Handle market prices request"""
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        crop = data.get('crop', 'Rice')
        
        # Generate price history
        prices = []
        base_price = random.randint(2000, 3000)
        
        for i in range(7):
            date = datetime.now() - timedelta(days=i)
            price_variation = random.randint(-100, 100)
            prices.append({
                "date": date.strftime("%Y-%m-%d"),
                "price": base_price + price_variation,
                "market": "Delhi Mandi"
            })
        
        response = {
            "crop": crop,
            "current_price": prices[0]["price"],
            "price_trend": "stable",
            "price_history": prices,
            "recommendations": [
                "Current prices are favorable for selling",
                "Market demand is steady"
            ]
        }
        
        self.wfile.write(json.dumps(response).encode())

    def handle_translate(self, data):
        """Handle translation request"""
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        text = data.get('text', '')
        target_language = data.get('target_language', 'hi')
        
        # Simple mock translations
        translations = {
            'hi': {'hello': 'नमस्ते', 'crop': 'फसल', 'soil': 'मिट्टी'},
            'ta': {'hello': 'வணக்கம்', 'crop': 'பயிர்', 'soil': 'மண்'},
            'te': {'hello': 'నమస్కారం', 'crop': 'పంట', 'soil': 'మట్టి'}
        }
        
        translated_text = translations.get(target_language, {}).get(text.lower(), f"[{target_language}] {text}")
        
        response = {
            "original_text": text,
            "translated_text": translated_text,
            "source_language": "en",
            "target_language": target_language,
            "confidence": 0.95
        }
        
        self.wfile.write(json.dumps(response).encode())

    def handle_speech_to_text(self, data):
        """Handle speech to text request"""
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        response = {
            "transcribed_text": "What is the best crop for my soil?",
            "language": "en",
            "confidence": 0.92
        }
        
        self.wfile.write(json.dumps(response).encode())

    def handle_text_to_speech(self, data):
        """Handle text to speech request"""
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        response = {
            "audio_url": "data:audio/wav;base64,mock_audio_data",
            "language": data.get('language', 'en'),
            "voice": data.get('voice', 'default')
        }
        
        self.wfile.write(json.dumps(response).encode())

    def handle_feedback(self, data):
        """Handle feedback submission"""
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        
        response = {
            "status": "success",
            "message": "Thank you for your feedback!",
            "feedback_id": f"fb_{random.randint(1000, 9999)}"
        }
        
        self.wfile.write(json.dumps(response).encode())

def run_server(port=8000):
    """Run the HTTP server"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, CropAdvisorHandler)
    print(f"🌾 Crop Advisor API Server running on http://localhost:{port}")
    print(f"📖 API Documentation: http://localhost:{port}/")
    print("Press Ctrl+C to stop the server")
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 Server stopped")
        httpd.server_close()

if __name__ == '__main__':
    run_server()
