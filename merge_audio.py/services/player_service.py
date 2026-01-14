import subprocess

class PlayerService:
    process = None

    @staticmethod
    def play(path):
        PlayerService.stop()
        PlayerService.process = subprocess.Popen(
            ["ffplay", "-nodisp", "-autoexit", path],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

    @staticmethod
    def stop():
        if PlayerService.process:
            PlayerService.process.terminate()
            PlayerService.process = None
