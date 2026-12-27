class Aeroplane:
    """Модель самолёта с инкапсуляцией, валидацией и сравнением."""

    def __init__(
        self,
        icao24: str,
        callsign: str,
        origin_country: str,
        velocity: float | None,
        baro_altitude: float | None,
    ):
        if not icao24 or not isinstance(icao24, str):
            raise ValueError("icao24 должен быть непустой строкой")
        if callsign is not None and not isinstance(callsign, str):
            raise ValueError("callsign должен быть строкой или None")
        if not origin_country or not isinstance(origin_country, str):
            raise ValueError("origin_country должен быть непустой строкой")
        if velocity is not None and velocity < 0:
            raise ValueError("velocity не может быть отрицательной")
        if baro_altitude is not None and baro_altitude < 0:
            raise ValueError("baro_altitude не может быть отрицательной")

        self.__icao24 = icao24
        self.__callsign = callsign.strip() if callsign else None
        self.__origin_country = origin_country
        self.__velocity = velocity
        self.__baro_altitude = baro_altitude

    @property
    def icao24(self) -> str:
        return self.__icao24

    @property
    def callsign(self) -> str | None:
        return self.__callsign

    @property
    def origin_country(self) -> str:
        return self.__origin_country

    @property
    def velocity(self) -> float | None:
        return self.__velocity

    @property
    def baro_altitude(self) -> float | None:
        return self.__baro_altitude

    def __lt__(self, other: "Aeroplane") -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return (self.__velocity or 0) < (other.velocity or 0)

    def __gt__(self, other: "Aeroplane") -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return (self.__velocity or 0) > (other.velocity or 0)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return (
            self.__icao24 == other.icao24
            and self.__callsign == other.callsign
            and self.__origin_country == other.origin_country
            and self.__velocity == other.velocity
            and self.__baro_altitude == other.baro_altitude
        )

    def compare_by_altitude(self, other: "Aeroplane") -> int:
        if not isinstance(other, Aeroplane):
            raise TypeError("Можно сравнивать только с объектом Aeroplane")
        self_alt = self.__baro_altitude or 0
        other_alt = other.baro_altitude or 0
        if self_alt < other_alt:
            return -1
        if self_alt > other_alt:
            return 1
        return 0

    def __str__(self) -> str:
        return (
            f"{self.__callsign or 'Unknown'} ({self.__origin_country}): "
            f"скорость {self.__velocity or 0} м/с, высота {self.__baro_altitude or 0} м"
        )

    def __repr__(self) -> str:
        return (
            f"Aeroplane(icao24={self.__icao24!r}, callsign={self.__callsign!r}, "
            f"origin_country={self.__origin_country!r}, velocity={self.__velocity!r}, "
            f"baro_altitude={self.__baro_altitude!r})"
        )

    @classmethod
    def cast_to_object_list(cls, data: dict) -> list["Aeroplane"]:
        """Преобразует сырой ответ opensky в список объектов Aeroplane."""
        states = data.get("states")
        if not states:
            return []
        aeroplanes = []
        for state in states:
            try:
                aeroplanes.append(
                    cls(
                        icao24=state[0],
                        callsign=state[1],
                        origin_country=state[2],
                        velocity=state[9],
                        baro_altitude=state[7],
                    )
                )
            except (ValueError, IndexError, TypeError):
                continue
        return aeroplanes
