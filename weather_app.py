import requests

def get_weather(city):
    api_key = "demo_key"
    url = "http://api.openweathermap.org/data/2.5/weather"
    
    params = {'q': city, 'appid': api_key, 'units': 'metric'}
    
    try:
        response = requests.get(url, params=params)
        if response.status_code == 200:
            data = response.json()
            return {
                'city': data['name'],
                'country': data['sys']['country'],
                'temp': data['main']['temp'],
                'feels_like': data['main']['feels_like'],
                'description': data['weather'][0]['description'],
                'humidity': data['main']['humidity']
            }
    except:
        pass
    return None

def show_weather(weather):
    if not weather:
        print("City not found!")
        return
    
    print(f"\nWeather in {weather['city']}, {weather['country']}")
    print("-" * 35)
    print(f"Temperature: {weather['temp']:.1f}C")
    print(f"Feels like: {weather['feels_like']:.1f}C")
    print(f"Condition: {weather['description'].title()}")
    print(f"Humidity: {weather['humidity']}%")

def main():
    print("Weather App")
    print("-" * 15)
    
    while True:
        city = input("\nEnter city (or 'quit'): ").strip()
        
        if city.lower() == 'quit':
            print("Goodbye!")
            break
        
        if city:
            weather = get_weather(city)
            show_weather(weather)

if __name__ == "__main__":
    main()