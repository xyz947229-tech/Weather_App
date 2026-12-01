
from django.shortcuts import render
import requests
import datetime

# Create your views here.

def home(request):

    if 'city' in request.POST:
        city = request.POST['city'].strip()
    else:
        city = 'indore'

    if not city:
        city = 'indore'

    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=b5ef347316aa525472223ee80197483c'

    PARAMS = {'units': 'metric'}

    try:

        # Fetch weather information
        response = requests.get(url, params=PARAMS, timeout=10)
        response.raise_for_status()
        data = response.json()

        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']

        day = datetime.date.today()

        # Fetch city image from Unsplash
        city_image = None

        try:

            image_url = 'https://api.unsplash.com/search/photos'

            image_params = {
                'query': f'{city} India',
                'client_id': 'I8s5sAxKk4zux12jl-UExXG3BmGHh-bzJ2O7EAHGsGY',
                'per_page': 5,
                'orientation': 'landscape'
            }

            image_response = requests.get(
                image_url,
                params=image_params,
                timeout=10
            )

            print("Image Status:", image_response.status_code)

            image_response.raise_for_status()

            image_data = image_response.json()

            print("Images found:", len(image_data.get('results', [])))

            if image_data['results']:
                city_image = image_data['results'][0]['urls']['regular']

        except (requests.RequestException, KeyError, ValueError) as e:
            print("Image Error:", e)

        return render(request, 'weather_App/index.html', {
            'description': description,
            'icon': icon,
            'temp': temp,
            'day': day,
            'city': city,
            'city_image': city_image,
            'exception_occurred': False
        })

    except (requests.RequestException, KeyError, ValueError) as e:

        print("Weather Error:", e)

        return render(request, 'weather_App/index.html', {
            'description': 'clear sky',
            'icon': '01d',
            'temp': 25,
            'day': datetime.date.today(),
            'city': 'indore',
            'city_image': None,
            'exception_occurred': True
        })
