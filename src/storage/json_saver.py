import json
from pathlib import Path

from src.models.aeroplane import Aeroplane
from src.storage.base_saver import BaseSaver


class JSONSaver(BaseSaver):
    """Сохранение и чтение самолётов в JSON-файл."""

    def __init__(self, filename: str = "data/aeroplanes.json"):
        self.filename = Path(filename)
        self.filename.parent.mkdir(parents=True, exist_ok=True)
        if not self.filename.exists():
            self.filename.write_text("[]", encoding="utf8")

    def _read_all(self) -> list[dict]:
        try:
            with open(self.filename, "r", encoding="utf8") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _write_all(self, data: list[dict]) -> None:
        with open(self.filename, "w", encoding="utf8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def add_aeroplane(self, aeroplane: Aeroplane) -> None:
        data = self._read_all()
        if any(item["icao24"] == aeroplane.icao24 for item in data):
            return
        data.append(
            {
                "icao24": aeroplane.icao24,
                "callsign": aeroplane.callsign,
                "origin_country": aeroplane.origin_country,
                "velocity": aeroplane.velocity,
                "baro_altitude": aeroplane.baro_altitude,
            }
        )
        self._write_all(data)

    def get_aeroplanes(self, **criteria) -> list[Aeroplane]:
        data = self._read_all()
        result = []
        for item in data:
            match = True
            for key, value in criteria.items():
                if item.get(key) != value:
                    match = False
                    break
            if match:
                result.append(Aeroplane(**item))
        return result

    def delete_aeroplane(self, aeroplane: Aeroplane) -> None:
        data = self._read_all()
        new_data = [item for item in data if item["icao24"] != aeroplane.icao24]
        self._write_all(new_data)
