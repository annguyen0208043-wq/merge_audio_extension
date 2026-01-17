import os
from datetime import datetime

class AudioFile:
    def __init__(self, path):
        self.path = path
        self.display_name = os.path.basename(path)
        self.ctime = datetime.fromtimestamp(os.path.getctime(path))

    @property
    def ctime_str(self):
        return self.ctime.strftime("%Y-%m-%d %H:%M:%S")

class FileService:
    def __init__(self):
        self.files = []

    def add_files(self, paths):
        for p in paths:
            self.files.append(AudioFile(p))

    def delete(self, index):
        del self.files[index]

    def rename(self, index, new_name):
        self.files[index].display_name = new_name

    def move(self, i1, i2):
        item = self.files.pop(i1)
        self.files.insert(i2, item)


    def reverse(self):
        self.files.reverse()

    def sort_by_time(self):
        self.files.sort(key=lambda x: x.ctime)
