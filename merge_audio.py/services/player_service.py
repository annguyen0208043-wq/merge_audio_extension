import tempfile
import subprocess
import os

class AudioService:
    @staticmethod
    def merge(files, output):
        with tempfile.NamedTemporaryFile(
            mode="w", delete=False, encoding="utf-8", suffix=".txt"
        ) as f:
            for file in files:
                f.write(f"file '{file.path.replace(\"'\", \"\\\\'\")}'\n")
            filelist = f.name

        try:
            subprocess.run([
                "ffmpeg",
                "-y",
                "-f", "concat",
                "-safe", "0",
                "-i", filelist,
                "-c:a", "libmp3lame",
                "-ab", "192k",
                output
            ], check=True)
        finally:
            os.remove(filelist)
