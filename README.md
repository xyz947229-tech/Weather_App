# Weather App

A simple Django web app that shows the current weather for any city, with a background photo of the city.

## Features

- Search weather by city name
- Shows temperature, weather condition, icon and today's date
- Displays a photo of the searched city
- Shows default data (Indore) if a city can't be found
- Responsive design for desktop and mobile

## Tech Stack

- Python 3
- Django
- HTML, CSS
- [OpenWeatherMap API](https://openweathermap.org/api) (weather data)
- [Unsplash API](https://unsplash.com/developers) (city photos)

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/xyz947229-tech/Weather_App.git
cd Weather_App/weather_project
```

### 2. Create a virtual environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS / Linux
```

### 3. Install dependencies

```bash
pip install django requests python-dotenv
```

### 4. Add your API keys

Get a free key from each service:

- OpenWeatherMap: https://openweathermap.org/api
- Unsplash (use the **Access Key**): https://unsplash.com/developers

Create a file named `.env` in the same folder as `manage.py` with this content:

```
WEATHER_API_KEY=your_openweather_key
UNSPLASH_ACCESS_KEY=your_unsplash_access_key
```

The `.env` file is ignored by git. Never commit your keys to GitHub.

### 5. Run the server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Project Structure

```
weather_project/
├── .env                           # Your API keys (not committed)
├── manage.py
├── weather_project/               # Django settings
└── weather_App/
    ├── static/weather_App/style.css
    ├── templates/weather_App/index.html
    ├── views.py                   # Weather + city image logic
    └── urls.py
```

## Usage

1. Type a city name in the search box.
2. Click **Search**.
3. See the city photo and its current weather below it.

## License

This project is for learning purposes. Feel free to use and modify it.