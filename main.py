def chunk_file(file_path, chunk_size=1024):
    with open(file_path, 'r') as file:
        while True:
            chunk = file.read(chunk_size)
            if not chunk:
                break
            yield chunk

def process_chunk(chunk):
    print(chunk)

def main():
    file_path = 'large_file.txt'
    for chunk in chunk_file(file_path):
        process_chunk(chunk)

class ChunkFile:
    def __init__(self, file_path, chunk_size=1024):
        self.file_path = file_path
        self.chunk_size = chunk_size

    def __iter__(self):
        with open(self.file_path, 'r') as file:
            while True:
                chunk = file.read(self.chunk_size)
                if not chunk:
                    break
                yield chunk

def process_file(file_path):
    for chunk in ChunkFile(file_path):
        print(chunk)

def main2():
    file_path = 'large_file.txt'
    process_file(file_path)