"""
Ultimate debug script - tells you EXACTLY what's wrong
Run: python ultimate_debug.py
"""
import os
import requests

print("\n" + "=" * 70)
print("ULTIMATE WEATHER API DEBUGGER")
print("=" * 70 + "\n")

# Check 1: Environment variables
print("CHECK 1: Environment Variables")
print("-" * 70)
openweather_key = os.environ.get('OPENWEATHER_API_KEY')
weather_key = os.environ.get('WEATHER_API_KEY')

if openweather_key:
    print(f"✓ OPENWEATHER_API_KEY is set: {openweather_key[:10]}...{openweather_key[-4:]}")
else:
    print("✗ OPENWEATHER_API_KEY is NOT set")

if weather_key:
    print(f"✓ WEATHER_API_KEY is set: {weather_key[:10]}...{weather_key[-4:]}")
else:
    print("✗ WEATHER_API_KEY is NOT set")

print()

# Check 2: Test WeatherAPI.com (if key exists)
if weather_key:
    print("CHECK 2: Testing WeatherAPI.com")
    print("-" * 70)
    url = "http://api.weatherapi.com/v1/current.json"
    params = {"key": weather_key, "q": "Toronto", "aqi": "no"}

    try:
        response = requests.get(url, params=params, timeout=10)
        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            data = response.json()
            print("✓✓✓ SUCCESS! WeatherAPI.com is WORKING! ✓✓✓")
            print(f"Location: {data['location']['name']}, {data['location']['country']}")
            print(f"Temperature: {data['current']['temp_c']}°C")
            print(f"Condition: {data['current']['condition']['text']}")
            print("\n>>> YOUR WEATHER API IS WORKING! <<<")
        elif response.status_code == 401:
            print("✗ UNAUTHORIZED - Invalid API key")
            print(f"Response: {response.text}")
            print("\nDid you copy the ENTIRE key from WeatherAPI.com dashboard?")
        elif response.status_code == 403:
            print("✗ FORBIDDEN - Key may not be activated")
            print(f"Response: {response.text}")
        else:
            print(f"✗ ERROR {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"✗ EXCEPTION: {e}")
    print()

# Check 3: Test OpenWeatherMap (if key exists)
if openweather_key:
    print("CHECK 3: Testing OpenWeatherMap")
    print("-" * 70)
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"q": "Toronto", "appid": openweather_key, "units": "metric"}

    try:
        response = requests.get(url, params=params, timeout=10)
        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            data = response.json()
            print("✓✓✓ SUCCESS! OpenWeatherMap is WORKING! ✓✓✓")
            print(f"Location: {data['name']}")
            print(f"Temperature: {data['main']['temp']}°C")
            print(f"Weather: {data['weather'][0]['description']}")
        elif response.status_code == 401:
            print("✗ UNAUTHORIZED - OpenWeatherMap key not working")
            print(f"Response: {response.text}")
            print("\nOpenWeatherMap's free tier has changed.")
            print("Recommendation: Use WeatherAPI.com instead!")
        else:
            print(f"✗ ERROR {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"✗ EXCEPTION: {e}")
    print()

# Check 4: Test internet connection
print("CHECK 4: Internet Connection")
print("-" * 70)
try:
    test_response = requests.get("https://www.google.com", timeout=5)
    if test_response.status_code == 200:
        print("✓ Internet connection is working")
    else:
        print("✗ Internet connection issue")
except Exception as e:
    print(f"✗ Cannot connect to internet: {e}")

print("\n" + "=" * 70)
print("NEXT STEPS:")
print("=" * 70)

if weather_key and not openweather_key:
    print("1. You have WEATHER_API_KEY set (good!)")
    print("2. Make sure your weather_service.py uses WEATHER_API_KEY")
    print("3. Restart server: uvicorn main:app --reload --port 8001")
elif openweather_key and not weather_key:
    print("1. You have OPENWEATHER_API_KEY but it's not working")
    print("2. Sign up for WeatherAPI.com: https://www.weatherapi.com/signup.aspx")
    print("3. Set key: $env:WEATHER_API_KEY=\"your_key\"")
    print("4. Update weather_service.py to use WEATHER_API_KEY")
elif not weather_key and not openweather_key:
    print("❌ NO API KEYS SET!")
    print("1. Sign up: https://www.weatherapi.com/signup.aspx")
    print("2. Get your API key from dashboard")
    print("3. Set it: $env:WEATHER_API_KEY=\"your_key\"")
    print("4. Run this script again")
else:
    print("Both keys are set - check results above to see which works")

print("=" * 70 + "\n")
