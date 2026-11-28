import os
import sys
import time
import requests


IG_USER_ID = os.environ["IG_USER_ID"]
ACCESS_TOKEN = os.environ["IG_ACCESS_TOKEN"]
IMAGE_URL = os.environ["IMAGE_URL"]
CAPTION = os.environ.get("CAPTION", "")
API_VERSION = os.environ.get("API_VERSION", "v24.0")

BASE_URL = f"https://graph.instagram.com/{API_VERSION}"


def main():
    print("Creating Instagram media container...")

    # 1. Create media container
    response = requests.post(
        f"{BASE_URL}/{IG_USER_ID}/media",
        data={
            "image_url": IMAGE_URL,
            "caption": CAPTION,
            "access_token": ACCESS_TOKEN,
        },
        timeout=60,
    )

    print("Container response:", response.text)
    response.raise_for_status()

    creation_id = response.json()["id"]
    print(f"Container created: {creation_id}")

    # Give Instagram time to process the image
    print("Waiting for Instagram to process the image...")
    time.sleep(10)

    # 2. Publish the container
    response = requests.post(
        f"{BASE_URL}/{IG_USER_ID}/media_publish",
        data={
            "creation_id": creation_id,
            "access_token": ACCESS_TOKEN,
        },
        timeout=60,
    )

    print("Publish response:", response.text)
    response.raise_for_status()

    post_id = response.json()["id"]

    print("================================")
    print("Instagram post published!")
    print(f"Post ID: {post_id}")
    print("================================")


if __name__ == "__main__":
    try:
        main()
    except requests.exceptions.HTTPError as e:
        print("\nInstagram API error:")
        print(e)
        sys.exit(1)
    except Exception as e:
        print("\nError:")
        print(e)
        sys.exit(1)
