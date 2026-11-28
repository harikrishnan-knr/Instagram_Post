
import os
import requests

IG_USER_ID = os.environ["IG_USER_ID"]
ACCESS_TOKEN = os.environ["IG_ACCESS_TOKEN"]
IMAGE_URL = os.environ["IMAGE_URL"]
CAPTION = os.environ.get("CAPTION", "Posted automatically using GitHub Actions!")

API_VERSION = os.environ["API_VERSION"]
BASE_URL = f"https://graph.facebook.com/{API_VERSION}"

# Step 1: Create media container
response = requests.post(
    f"{BASE_URL}/{IG_USER_ID}/media",
    data={
        "image_url": https://raw.githubusercontent.com/harikrishnan-knr/Instagram_Post/main/image/post.jpg,
        "caption": CAPTION,
        "access_token": ACCESS_TOKEN
    },
    timeout=30
)
response.raise_for_status()

creation_id = response.json()["id"]
print("Media container created:", creation_id)

# Step 2: Publish image
response = requests.post(
    f"{BASE_URL}/{IG_USER_ID}/media_publish",
    data={
        "creation_id": creation_id,
        "access_token": ACCESS_TOKEN
    },
    timeout=30
)
response.raise_for_status()

print("Instagram post published!")
print("Post ID:", response.json()["id"])
