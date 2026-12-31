
import os
import random
import requests
from moviepy import ImageClip, AudioFileClip, CompositeVideoClip
from PIL import Image, ImageDraw, ImageFont

OUTPUT = "videos"
os.makedirs(OUTPUT, exist_ok=True)

FACTS = [
    ("SPACE IS SILENT", "Sound cannot travel through the vacuum of space."),
    ("OCTOPUS HAS 3 HEARTS", "Two pump blood to the gills, one to the body."),
    ("VENUS IS EXTREMELY HOT", "Venus is hotter than Mercury despite being farther from the Sun."),
    ("SHARKS ARE ANCIENT", "Sharks existed before trees appeared on Earth."),
    ("HONEY LASTS A LONG TIME", "Properly stored honey can remain edible for an exceptionally long time.")
]

def create_video(index, title, fact):
    image = Image.new("RGB", (1080, 1920), (12, 18, 35))
    draw = ImageDraw.Draw(image)

    try:
        font_big = ImageFont.truetype("DejaVuSans-Bold.ttf", 76)
        font_small = ImageFont.truetype("DejaVuSans.ttf", 43)
    except:
        font_big = ImageFont.load_default()
        font_small = font_big

    draw.text((75, 650), title, fill="white", font=font_big)
    draw.text((75, 950), fact, fill=(100, 220, 255),
              font=font_small, spacing=18)

    image_path = f"{OUTPUT}/frame_{index}.png"
    image.save(image_path)

    clip = ImageClip(image_path).with_duration(12)
    clip.write_videofile(
        f"{OUTPUT}/short_{index}.mp4",
        fps=24,
        codec="libx264",
        audio=False,
        logger=None
    )
    print(f"Created video {index}")

def main():
    for i in range(1, 11):
        title, fact = random.choice(FACTS)
        create_video(i, title, fact)

    print("Finished creating 10 videos!")

if __name__ == "__main__":
    main()
