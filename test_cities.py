import unittest
from city_functions import city_country

class CitiesTestCase(unittest.TestCase):
    """Tests for city_functions.py."""

    def test_city_country(self):
        formatted_city = city_country('monterey', 'mexico')
        self.assertEqual(formatted_city, 'Monterey, Mexico')

if __name__ == '__main__':
    unittest.main()
