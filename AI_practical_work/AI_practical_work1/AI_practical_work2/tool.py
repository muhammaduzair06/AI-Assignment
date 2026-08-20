from agents import function_tool


@function_tool
def get_weather(city: str) -> str:
    """Get the current weather of a city."""

    weather_data = {
        "karachi": "Sunny, 32°C",
        "lahore": "Cloudy, 28°C",
        "islamabad": "Pleasant, 25°C",
        "peshawar": "Sunny, 30°C"
    }

    return weather_data.get(
        city.lower(),
        f"Weather information for {city} is not available."
    )