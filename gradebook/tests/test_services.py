
from unittest.mock import patch, Mock

import requests

from gradebook.services import fetch


@patch("gradebook.services.requests.get")
def test_fetch_success(mock_get):
    mock_response = Mock()

    mock_response.json.return_value = {
        "id": 1,
        "name": "Lakshmi",
    }

    mock_response.raise_for_status.return_value = None
    mock_get.return_value = mock_response

    result = fetch(1)

    assert result == {
        "id": 1,
        "name": "Lakshmi",
    }

    mock_get.assert_called_once()


@patch("gradebook.services.requests.get")
def test_fetch_timeout(mock_get):
    mock_get.side_effect = requests.exceptions.Timeout

    result = fetch(1)

    assert result is None
    mock_get.assert_called_once()


@patch("gradebook.services.requests.get")
def test_fetch_connection_error(mock_get):
    mock_get.side_effect = requests.exceptions.ConnectionError

    result = fetch(1)

    assert result is None
    mock_get.assert_called_once()
