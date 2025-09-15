import time
import sys
import os
import mimetypes
from google import genai
from google.genai.types import GenerateVideosConfig, Image
import mimetypes

if len(sys.argv) not in [2, 3]:
    print("Usage: GOOGLE_API_KEY=your_api_key python main.py <prompt> [image_path]")
    print("Example: GOOGLE_API_KEY=abc123 python main.py 'A dog playing' ./image.jpg")
    sys.exit(1)

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    print("Error: GOOGLE_API_KEY environment variable not set")
    sys.exit(1)

client = genai.Client(api_key=api_key)

prompt = sys.argv[1]
image_path = sys.argv[2] if len(sys.argv) == 3 else None

if image_path:
    # Use Image.from_file method
    image = Image.from_file(location=image_path)

    # Step 2: Generate video with Veo 3 using the image parameter directly
    operation = client.models.generate_videos(
        model="veo-3.0-generate-001",
        prompt=prompt,
        image=image,
    )
else:
    # Step 1: Generate an image with Imagen.
    imagen = client.models.generate_images(
        model="imagen-4.0-generate-001",
        prompt=prompt,
    )

    # Debug: let's see what the image object looks like
    print("Generated image object:")
    print(f"Type: {type(imagen.generated_images[0].image)}")
    print(f"Dir: {dir(imagen.generated_images[0].image)}")
    print(f"Image object: {imagen.generated_images[0].image}")

    # Step 2: Generate video with Veo 3 using the generated image.
    operation = client.models.generate_videos(
        model="veo-3.0-generate-001",
        prompt=prompt,
        image=imagen.generated_images[0].image,
    )

# Poll the operation status until the video is ready.
while not operation.done:
    print("Waiting for video generation to complete...")
    time.sleep(10)
    operation = client.operations.get(operation)

# Download the video.
video = operation.response.generated_videos[0]
client.files.download(file=video.video)
video.video.save("veo3_with_image_input.mp4")
print("Generated video saved to veo3_with_image_input.mp4")