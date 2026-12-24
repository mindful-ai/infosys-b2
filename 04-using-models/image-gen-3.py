from io import BytesIO
import os
from google import genai
from google.genai import types
from PIL import Image

# Initialize the Gemini client using the environment API key
client = genai.Client(api_key=r"")

# Request image generation using a free-tier flash image model
response = client.models.generate_content(
    model="gemini-2.5-flash-image",
    contents="A cute red panda astronaut floating in space, digital art",
    config=types.GenerateContentConfig(
        response_modalities=[types.Modality.TEXT, types.Modality.IMAGE]
    ),
)

# Iterate through response parts to find and save the generated image
for part in response.candidates[0].content.parts:
  if part.inline_data is not None:
    image = Image.open(BytesIO(part.inline_data.data))
    image.save("gemini_output.png")
    print("Image saved successfully as gemini_output.png!")
    break