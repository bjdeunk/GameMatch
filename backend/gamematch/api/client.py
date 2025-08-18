import os
import requests
import pandas as pd


api_key = os.getenv("Steam_api_key")


def get_owned_games(api_key: str, user_id: str):
    """
     Retrieve a list of games owned by a Steam user.
    
     Parameters:
        api_key (str): Your Steam Web API key.
        user_id (str): The Steam user's 64-bit SteamID.

         Returns:
        pd.DataFrame: A DataFrame with the following columns:
            - 'appid': The unique ID of the game on Steam.
            - 'name': The game's name.
            - 'playtime_forever': Total playtime in minutes.
    """

    # Steam API endpoint
    url = "http://api.steampowered.com/IPlayerService/GetOwnedGames/v0001/"

    # Paramaters to pass to the API request
    params = {
        "key": api_key,
        "steamid": user_id,
        "include_appinfo": 1,
        "include_played_free_games": 1,
        "format": "json"
    }

    # Send a get request to the Steam API
    response = requests.get(url, params=params)

    #raise an exception if the request failed
    response.raise_for_status()

    # Parse data into a Python dictionary
    data = response.json()

    #extract the list of games, default to empty list if owned games is empty
    games = data.get("response", {}).get("games", [])

    # convert relevant columns to pandas DataFrame
    games_list = pd.DataFrame(games)[["appid", "name", "playtime_forever"]]
   
    return games_list