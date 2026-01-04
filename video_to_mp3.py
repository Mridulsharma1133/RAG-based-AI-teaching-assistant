# convert the videos to mp3
import os
import subprocess

files = os.listdir("videos")


for file in files:
    tutorial_number = file.split("#")[1][:-4]
    file_name = file.split("｜")[0][3:]
    print(tutorial_number, file_name)
    subprocess.run(["ffmpeg", 
                    "-i",
                    f"videos/{file}",
                    "-t",
                    "10", 
                    f"audios/{tutorial_number}_{file_name}.mp3"])
    