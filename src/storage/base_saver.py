from abc import ABC, abstractmethod

from src.models.aeroplane import Aeroplane


class BaseSaver(ABC):
    """Абстрактный класс для работы с хранилищем самолётов."""

    @abstractmethod
    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Добавляет самолёт в хранилище."""
        pass

    @abstractmethod
    def get_aeroplanes(self, **criteria) -> list[Aeroplane]:
        """Возвращает список самолётов, отфильтрованных по критериям."""
        pass

    @abstractmethod
    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        """Удаляет самолёт из хранилища."""
        pass
