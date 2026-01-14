import subprocess

class AudioService:
    @staticmethod
    def merge(files, output):
        with open("filelist.txt", "w", encoding="utf-8") as f:
            for file in files:
                f.write(f"file '{file.path}'\n")

        subprocess.run([
            "ffmpeg",
            "-f", "concat",
            "-safe", "0",
            "-i", "filelist.txt",
            "-c:a", "libmp3lame",
            "-ab", "192k",
            output
        ], check=True)
