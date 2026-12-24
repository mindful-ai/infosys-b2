
import os
import base64
from openai import OpenAI

url = r"C:\Users\mindf\OneDrive\Projects\mindful-learning-academy\sapient-ai\classwork\ps2026-ai\key-vault\openrouter\api.key"
with open(url) as f:
    api_key = f.read().strip()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

# Request image generation
response = client.chat.completions.create(
    model="nvidia/nemotron-3.5-embed-1b:free",
    messages=[
        {
            "role": "user",
            "content": "Generate a beautiful landscape with mountains, "
                       "a lake, and a sunset."
        }
    ],
)

# Inspect the response: image-capable models may return image data
# in a response content block rather than ordinary text.
message = response.choices[0].message

if message.images:
    image_url = message.images[0].image_url.url

    # Decode a base64 data URL and save as PNG
    if image_url.startswith("data:image/"):
        header, encoded = image_url.split(",", 1)
        image_bytes = base64.b64decode(encoded)

        with open("generated_image.png", "wb") as f:
            f.write(image_bytes)

        print("Saved generated_image.png")
    else:
        print("Image returned as a URL:", image_url)
else:
    print("No image returned. Check model support and response format.")
    print(message.content)
