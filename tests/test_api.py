from unittest.mock import patch, MagicMock
import pytest

from src.api.aeroplanes_api import AeroplanesAPI


@patch("src.api.aeroplanes_api.requests.get")
def test_get_coordinates(mock_get):
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = [
        {"boundingbox": ["41.0", "83.0", "-141.0", "-52.0"]}
    ]
    mock_get.return_value = mock_response

    api = AeroplanesAPI()
    coords = api.get_coordinates("Canada")
    assert coords == [41.0, 83.0, -141.0, -52.0]


@patch("src.api.aeroplanes_api.requests.get")
def test_get_aeroplanes(mock_get):
    mock_response_coords = MagicMock()
    mock_response_coords.status_code = 200
    mock_response_coords.json.return_value = [
        {"boundingbox": ["41.0", "83.0", "-141.0", "-52.0"]}
    ]

    mock_response_aeroplanes = MagicMock()
    mock_response_aeroplanes.status_code = 200
    mock_response_aeroplanes.json.return_value = {
        "states": [["4b1812", "SWR438A", "Switzerland", 0, 0, 0, 0, 4267.2, False, 189.7, 0, 0, None, 0, "2061", False, 0]]
    }

    mock_get.side_effect = [mock_response_coords, mock_response_aeroplanes]

    api = AeroplanesAPI()
    data = api.get_aeroplanes("Canada")
    assert "states" in data
    assert len(data["states"]) == 1


@patch("src.api.aeroplanes_api.requests.get")
def test_connect_success(mock_get):
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_get.return_value = mock_response

    api = AeroplanesAPI()
    assert api.connect() is True


@patch("src.api.aeroplanes_api.requests.get")
def test_connect_failure(mock_get):
    import requests
    mock_get.side_effect = requests.RequestException("Connection error")
    api = AeroplanesAPI()
    assert api.connect() is False