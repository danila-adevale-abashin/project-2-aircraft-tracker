import pytest

from src.models.aeroplane import Aeroplane
from src.storage.json_saver import JSONSaver


@pytest.fixture
def saver(tmp_path):
    return JSONSaver(str(tmp_path / "aeroplanes.json"))


def test_add_and_get(saver):
    a = Aeroplane("1", "A", "X", 100, 1000)
    saver.add_aeroplane(a)
    result = saver.get_aeroplanes()
    assert len(result) == 1
    assert result[0].icao24 == "1"


def test_add_duplicate(saver):
    a = Aeroplane("1", "A", "X", 100, 1000)
    saver.add_aeroplane(a)
    saver.add_aeroplane(a)
    assert len(saver.get_aeroplanes()) == 1


def test_delete(saver):
    a = Aeroplane("1", "A", "X", 100, 1000)
    saver.add_aeroplane(a)
    saver.delete_aeroplane(a)
    assert len(saver.get_aeroplanes()) == 0


def test_get_with_filter(saver):
    a1 = Aeroplane("1", "A", "X", 100, 1000)
    a2 = Aeroplane("2", "B", "Y", 200, 2000)
    saver.add_aeroplane(a1)
    saver.add_aeroplane(a2)
    result = saver.get_aeroplanes(origin_country="X")
    assert len(result) == 1
    assert result[0].icao24 == "1"
