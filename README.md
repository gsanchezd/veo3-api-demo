# Veo 3 Video Generator

A Python script to generate videos using Google's Veo 3 model with optional image input.

## Features

- Generate videos from text prompts using Veo 3
- Optional: Use your own image as input for video generation
- Fallback: Auto-generate image with Imagen if no image provided

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set your Google API key:
```bash
export GOOGLE_API_KEY="your_api_key_here"
```

## Usage

### Generate video from text prompt only:
```bash
GOOGLE_API_KEY=your_api_key python main.py "A dog playing in the park"
```

### Generate video from text prompt + image:
```bash
GOOGLE_API_KEY=your_api_key python main.py "A dog playing in the park" ./my_image.jpg
```

## Output

- Generated videos are saved as `veo3_with_image_input.mp4`
- The script polls the generation status and shows progress

## Requirements

- Python 3.7+
- Google GenAI API key
- Supported image formats: JPG, PNG, etc.

## API Models Used

- **Veo 3**: `veo-3.0-generate-001` for video generation
- **Imagen**: `imagen-4.0-generate-001` for image generation (when no image provided)