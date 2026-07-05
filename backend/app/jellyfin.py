import requests

from app.config import JELLYFIN_API_KEY, JELLYFIN_URL


class JellyfinClient:

    def __init__(self):
        self.headers = {
            "X-Emby-Token": JELLYFIN_API_KEY
        }

    def get_series(self):

        users = requests.get(
            f"{JELLYFIN_URL}/Users",
            headers=self.headers
        ).json()

        if not users:
            return []

        user_id = users[0]["Id"]

        response = requests.get(
            f"{JELLYFIN_URL}/Users/{user_id}/Items",
            headers=self.headers,
            params={
                "Recursive": True,
                "IncludeItemTypes": "Series",
                "Fields": "ProviderIds"
            }
        )

        response.raise_for_status()

        return response.json()["Items"]
