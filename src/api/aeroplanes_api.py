import requests

from src.api.base_api import BaseAPI


class AeroplanesAPI(BaseAPI):
    """Реализация API для получения информации о самолётах."""

    def __init__(self):
        self.__openstreetmap_url = "https://nominatim.openstreetmap.org/search"
        self.__opensky_url = "https://opensky-network.org/api/states/all"
        self.__aeroplanes = None

    def connect(self) -> bool:
        """Проверяет доступность nominatim."""
        try:
            response = requests.get(self.__openstreetmap_url, timeout=5)
            return response.status_code == 200
        except requests.RequestException:
            return False

    def get_coordinates(self, country: str) -> list[float]:
        """Возвращает boundingbox для страны."""
        headers = {"User-Agent": "coursework-app/1.0"}
        params = {"country": country, "format": "json", "limit": 1}

        response = requests.get(
            self.__openstreetmap_url, params=params, headers=headers, timeout=10
        )
        response.raise_for_status()
        data = response.json()

        if not data:
            raise ValueError(f"Страна '{country}' не найдена")

        boundingbox = data[0].get("boundingbox")
        if not boundingbox or len(boundingbox) != 4:
            raise ValueError("Некорректный формат boundingbox")

        return [float(coord) for coord in boundingbox]

    def get_aeroplanes(self, country: str) -> dict:
        """Возвращает сырые данные о самолётах в воздушном пространстве страны."""
        coords = self.get_coordinates(country)

        params = {
            "lamin": coords[0],
            "lamax": coords[1],
            "lomin": coords[2],
            "lomax": coords[3],
        }

        response = requests.get(self.__opensky_url, params=params, timeout=10)
        response.raise_for_status()
        self.__aeroplanes = response.json()
        return self.__aeroplanes