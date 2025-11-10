import zipfile

def decompress_zip(archive, destination):
    with zipfile.ZipFile(archive, "r") as file:
        file.extractall(destination)


if __name__ == "__main__":
    decompress_zip("compressed.zip", "test")