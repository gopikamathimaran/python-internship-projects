Project 05 – Weather App with Live OpenWeather API

Project Description

This project is a Python-based Weather Application that fetches real-time weather information and a 5-day forecast for different cities using the OpenWeather API.

Features

- Get real-time weather details for any valid city.
- Display temperature in Celsius.
- Display humidity percentage.
- Display weather description.
- Display wind speed.
- Show a 5-day weather forecast.
- Handle invalid city names.
- Handle API and network errors.
- Securely store the API key using a ".env" file.

Technologies Used

- Python 3
- Requests Library
- Python-dotenv
- OpenWeather API
- JSON

Project Files

- "weather_app.py" – Main Python application.
- ".env" – Stores the API key securely (not uploaded to GitHub).
- ".gitignore" – Prevents the ".env" file from being uploaded.

How to Run

1. Install Python 3.

2. Install the required packages:
   
   "py -m pip install requests python-dotenv"

3. Create a free account at https://openweathermap.org/

4. Generate an API key.

5. Create a ".env" file and add:
   
   "OPENWEATHER_KEY=your_api_key_here"

6. Run the application:
   
   "py weather_app.py"

7. Enter a city name to view its weather details.

Testing

The application was tested with different cities, including Chennai, Thanjavur, Trichy, Madurai, Bengaluru, Mumbai, and Mannargudi.

API Key Security

The API key is stored in the ".env" file and excluded from GitHub using ".gitignore". The API key is never included in the source code or public repository.

Learning Outcomes

- Learned REST API integration using Python.
- Practiced sending HTTP requests using Requests.
- Learned JSON response parsing.
- Understood how to use API keys securely.
- Practiced error handling.
- Learned to fetch and display real-time weather forecasts.

Conclusion

This project helped me gain practical experience in connecting Python applications with real-world cloud APIs and handling live weather data.