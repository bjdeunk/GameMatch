import unittest
import pandas as pd
from unittest.mock import patch, Mock
from gamematch.api.client import get_owned_games

class TestApi(unittest.TestCase):
    def test_get_owned_games(self):
        # Generate the fake response
        fake_response = {
            "response": {
                "games": [
                    {"appid": 440, "name": "Team Fortress 2", "playtime_forever": 5000},
                    {"appid": 70, "name": "Half-Life", "playtime_forever": 300}
                ]
            }
        }
        #use patch to send the fake response to our function, and set return as a variable
        with patch("gamematch.api.client.requests.get") as mock_get:
            mock_get.return_value.status_code = 200
            mock_get.return_value.json.return_value = fake_response


            #generate our actual results
            actual_results = get_owned_games("fake_key", "fake_id")
        #generate our expected results
        expected_results = pd.DataFrame(
            [
            {"appid": 440, "name": "Team Fortress 2", "playtime_forever": 5000},
            {"appid": 70, "name": "Half-Life", "playtime_forever": 300},
            ],
            columns=["appid", "name", "playtime_forever"]
        )
        # test that actual and expected results are equal
        pd.testing.assert_frame_equal(actual_results.reset_index(drop=True), expected_results.reset_index(drop=True))