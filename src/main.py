import sys
from htmlpage import deploy, generate_pages


def main():
    base_path: str
    if len(sys.argv) < 2:
        base_path = "./"
    else:
        base_path = sys.argv[1]
    deploy()
    generate_pages(base_path)


if __name__ == "__main__":
    main()
