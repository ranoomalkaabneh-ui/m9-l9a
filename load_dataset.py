import os
import requests


FUSEKI_DATA_URL = "http://localhost:3030/recipes/data"
TTL_FILE = "recipes_partial.ttl"
FUSEKI_USER = os.getenv("FUSEKI_USER", "admin")
FUSEKI_PASSWORD = os.getenv("FUSEKI_PASSWORD", "admin")


def main():
    with open(TTL_FILE, "rb") as f:
        response = requests.post(
            FUSEKI_DATA_URL,
            data=f,
            headers={"Content-Type": "text/turtle"},
            auth=(FUSEKI_USER, FUSEKI_PASSWORD),
        )

    response.raise_for_status()
    print("Dataset loaded successfully.")


if __name__ == "__main__":
    main()