import subprocess
import os

input_video = "videos"
output_folder = "audios"
output_video = f"audios/sample.mp3"

os.makedirs(output_folder, exist_ok=True)
for video in input_video:
    subprocess.run([
        "ffmpeg",
        "-i", input_video,
        "-t", "10",
        output_video
    ])

print("10-second clip created successfully")
