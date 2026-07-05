from fastapi import FastAPI

from app.jellyfin import JellyfinClient

app = FastAPI(title="FillerSense")

client = JellyfinClient()


@app.get("/")
def root():
    return {
        "app": "FillerSense",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/series")
def series():

    shows = client.get_series()

    return [
        {
            "id": show["Id"],
            "name": show["Name"]
        }
        for show in shows
    ]
