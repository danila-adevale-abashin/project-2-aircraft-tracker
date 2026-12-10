import pytest

from src.models.aeroplane import Aeroplane


def test_aeroplane_init_valid():
    a = Aeroplane("4b1812", "SWR438A", "Switzerland", 189.7, 4267.2)
    assert a.icao24 == "4b1812"
    assert a.callsign == "SWR438A"
    assert a.origin_country == "Switzerland"
    assert a.velocity == 189.7
    assert a.baro_altitude == 4267.2


def test_aeroplane_invalid_velocity():
    with pytest.raises(ValueError):
        Aeroplane("4b1812", "SWR438A", "Switzerland", -10, 4267.2)


def test_aeroplane_invalid_altitude():
    with pytest.raises(ValueError):
        Aeroplane("4b1812", "SWR438A", "Switzerland", 10, -1)


def test_aeroplane_invalid_icao24():
    with pytest.raises(ValueError):
        Aeroplane("", "SWR438A", "Switzerland", 100, 1000)


def test_aeroplane_compare_speed():
    a = Aeroplane("1", "A", "X", 100, 1000)
    b = Aeroplane("2", "B", "Y", 200, 2000)
    assert a < b
    assert b > a
    assert not (a == b)


def test_aeroplane_compare_altitude():
    a = Aeroplane("1", "A", "X", 100, 1000)
    b = Aeroplane("2", "B", "Y", 200, 2000)
    assert a.compare_by_altitude(b) == -1
    assert b.compare_by_altitude(a) == 1
    assert a.compare_by_altitude(a) == 0


def test_cast_to_object_list():
    data = {
        "states": [
            ["4b1812", "SWR438A", "Switzerland", 0, 0, 0, 0, 4267.2, False, 189.7, 0, 0, None, 0, "2061", False, 0]
        ]
    }
    planes = Aeroplane.cast_to_object_list(data)
    assert len(planes) == 1
    assert planes[0].callsign == "SWR438A"


def test_cast_to_object_list_empty():
    assert Aeroplane.cast_to_object_list({"states": []}) == []
    assert Aeroplane.cast_to_object_list({}) == []
