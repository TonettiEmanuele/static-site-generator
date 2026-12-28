import os
import shutil


def main():
    deploy("./static/", "./public/")


def deploy(source: str, destination: str):
    if not os.path.exists(source):
        raise ValueError("Source is not a valid path")
    if os.path.exists(destination):
        if os.path.isdir(destination):
            shutil.rmtree(destination)
            os.mkdir(destination)
        else:
            os.remove(destination)
            os.mkdir(destination)
    else:
        os.mkdir(destination)
    files = os.listdir(source)
    for file in files:
        file_path = os.path.join(source, file)
        dest_path = os.path.join(destination, file)
        if os.path.isfile(file_path):
            shutil.copy(file_path, dest_path)
        else:
            os.mkdir(dest_path)
            deploy(source=file_path, destination=dest_path)


if __name__ == "__main__":
    main()
