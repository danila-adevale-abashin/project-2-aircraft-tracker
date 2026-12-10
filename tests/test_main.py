import pytest
from unittest.mock import patch, MagicMock

from src.main import (
    filter_aeroplanes,
    get_aeroplanes_by_altitude,
    sort_aeroplanes,
    get_top_aeroplanes,
    print_aeroplanes,
    user_interaction,
)
from src.models.aeroplane import Aeroplane


@pytest.fixture
def planes():
    return [
        Aeroplane("1", "A", "Russia", 100, 1000),
        Aeroplane("2", "B", "USA", 200, 2000),
        Aeroplane("3", "C", "Russia", 300, 3000),
    ]


def test_filter_aeroplanes(planes):
    result = filter_aeroplanes(planes, ["Russia"])
    assert len(result) == 2
    assert all(a.origin_country == "Russia" for a in result)


def test_filter_aeroplanes_empty(planes):
    assert filter_aeroplanes(planes, []) == planes


def test_get_aeroplanes_by_altitude(planes):
    result = get_aeroplanes_by_altitude(planes, "1500-2500")
    assert len(result) == 1
    assert result[0].baro_altitude == 2000


def test_get_aeroplanes_by_altitude_invalid(planes):
    assert get_aeroplanes_by_altitude(planes, "abc") == planes


def test_sort_aeroplanes(planes):
    sorted_planes = sort_aeroplanes(planes)
    assert sorted_planes[0].baro_altitude == 3000
    assert sorted_planes[-1].baro_altitude == 1000


def test_get_top_aeroplanes(planes):
    assert len(get_top_aeroplanes(planes, 2)) == 2


def test_print_aeroplanes(planes, capsys):
    print_aeroplanes(planes)
    captured = capsys.readouterr()
    assert "A (Russia)" in captured.out


@patch("src.main.AeroplanesAPI")
@patch("src.main.JSONSaver")
@patch("src.main.input", side_effect=["Russia", "2", "", "1000-3000"])
def test_user_interaction_success(mock_input, mock_saver_cls, mock_api_cls):
    mock_api = mock_api_cls.return_value
    mock_api.get_aeroplanes.return_value = {
        "states": [
            ["1", "A", "Russia", 0, 0, 0, 0, 1000, False, 100, 0, 0, None, 0, "2061", False, 0],
            ["2", "B", "Russia", 0, 0, 0, 0, 2000, False, 200, 0, 0, None, 0, "2061", False, 0],
        ]
    }

    mock_saver = mock_saver_cls.return_value
    mock_saver.add_aeroplane.return_value = None

    user_interaction()

    assert mock_api.get_aeroplanes.called
    assert mock_saver.add_aeroplane.call_count == 2


@patch("src.main.AeroplanesAPI")
@patch("src.main.JSONSaver")
@patch("src.main.input", side_effect=["Russia", "abc", "", ""])
def test_user_interaction_invalid_top_n(mock_input, mock_saver_cls, mock_api_cls):
    mock_api = mock_api_cls.return_value
    mock_api.get_aeroplanes.return_value = {
        "states": [
            ["1", "A", "Russia", 0, 0, 0, 0, 1000, False, 100, 0, 0, None, 0, "2061", False, 0],
        ]
    }
    user_interaction()


@patch("src.main.AeroplanesAPI")
@patch("src.main.JSONSaver")
@patch("src.main.input", side_effect=["Unknown", "5", "", ""])
def test_user_interaction_error(mock_input, mock_saver_cls, mock_api_cls):
    mock_api = mock_api_cls.return_value
    mock_api.get_aeroplanes.side_effect = Exception("API error")
    user_interaction()


@patch("src.main.AeroplanesAPI")
@patch("src.main.JSONSaver")
@patch("src.main.input", side_effect=["Unknown", "5", "", ""])
def test_user_interaction_empty(mock_input, mock_saver_cls, mock_api_cls):
    mock_api = mock_api_cls.return_value
    mock_api.get_aeroplanes.return_value = {"states": []}
    user_interaction()