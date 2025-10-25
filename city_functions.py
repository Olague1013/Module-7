def city_country(city, country, population=None, language=None):
    """Return formatted string with optional population and language."""
    result = f"{city.title()}, {country.title()}"
    if population:
        result += f" - population {population}"
    if language:
        result += f", {language.title()}"
    return result

# Example calls
print(city_country("monterey", "mexico"))
print(city_country("monterey", "mexico", 3000000))
print(city_country("monterey", "mexico", 3000000, "spanish"))

