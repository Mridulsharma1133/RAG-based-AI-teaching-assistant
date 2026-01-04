import subprocess

playlist_url = "https://www.youtube.com/playlist?list=PLu0W_9lII9agq5TrH9XLIKQvv0iaF2X3w"

subprocess.run([
    "yt-dlp",
    "-f", "best",
    "-o", "videos/%(playlist_index)s_%(title)s.%(ext)s",
    "--playlist-items", "1-10",
    playlist_url
])
