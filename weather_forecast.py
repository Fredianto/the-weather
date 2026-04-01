import requests
from datetime import datetime
import sys

def get_weather_forecast(api_key=None):
    """
    Display the weather forecast for Jakarta for the next 5 days using OpenWeatherMap API
    
    Args:
        api_key: Optional API key to use instead of the default
    """
   
    API_KEY = api_key if api_key else "eb74fd460d54cace0d53f35b454654e0"
    CITY = "Jakarta"
    
   
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={CITY}&appid={API_KEY}&units=metric"
    
    try:
      
        response = requests.get(url)
        
        # Check if the request was successful
        if response.status_code == 401:
            print("\nERROR: Invalid or Expired API Key")
            try:
                error_data = response.json()
                print(f"API Response: {error_data}")
            except:
                pass
            print("\nPossible reasons:")
            print("- API key belum aktif (tunggu 1-2 jam setelah pembuatan)")
            print("- API key salah atau expired")
            print("\nCara menggunakan:")
            print("1. Pastikan API key sudah aktif di https://home.openweathermap.org/api_keys")
            print("2. Ganti API_KEY di script (line 13), atau")
            print("3. Jalankan: python weather_forecast.py YOUR_API_KEY")
            print("\nContoh: python weather_forecast.py YOUR_NEW_API_KEY")
            return
        
        response.raise_for_status()
        data = response.json()
       
       
        daily_temps = {}
        
        for item in data['list']:
          
            dt = datetime.fromtimestamp(item['dt'])
            date_key = dt.strftime('%Y-%m-%d')
            day_name = dt.strftime('%a, %d %b %Y')
            
            
            if date_key not in daily_temps:
                daily_temps[date_key] = {
                    'day_name': day_name,
                    'temps': []
                }
            
            daily_temps[date_key]['temps'].append(item['main']['temp'])
        
       
        print("Weather Forecast:")
        
        count = 0
        for date_key in sorted(daily_temps.keys()):
            if count >= 5:
                break
            
           
            avg_temp = sum(daily_temps[date_key]['temps']) / len(daily_temps[date_key]['temps'])
            
            print(f"{daily_temps[date_key]['day_name']}: {avg_temp:.2f}°C")
            count += 1
    
    except requests.exceptions.RequestException as e:
        print(f"Error fetching weather data: {e}")
    except KeyError as e:
        print(f"Error parsing weather data: {e}")

if __name__ == "__main__":
    # Check if API key is provided as command line argument
    if len(sys.argv) > 1:
        user_api_key = sys.argv[1]
        print(f"Using provided API key: {user_api_key[:8]}...")
        get_weather_forecast(user_api_key)
    else:
        get_weather_forecast()
