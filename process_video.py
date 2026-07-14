# Converts the videos to  mp4
import os
import subprocess

files=os.listdir("video")
for file in files:
    # print(file)
    day_wise=file.split(" (")[0].split(" -")
    # print(day_wise)
    file_name=file.split(" _ ")[0]
    print(day_wise,file_name)
    # subprocess.run(["ffmpeg","-i",f"video/{file}",f"audios/{day_wise},{file_name}.mp3"])
