from abc import ABC, abstractmethod


class BaseAPI(ABC):
    """Абстрактный класс для работы с внешними API."""

    @abstractmethod
    def connect(self) -> bool:
        """Проверяет доступность API. Возвращает True, если API доступен."""
        pass

    @abstractmethod
    def get_coordinates(self, country: str) -> list[float]:
        """Возвращает boundingbox для указанной страны.
        Формат: [south_lat, north_lat, west_lon, east_lon].
        """
        pass

    @abstractmethod
    def get_aeroplanes(self, country: str) -> dict:
        """Возвращает сырые данные о самолётах в воздушном пространстве страны."""
        pass
