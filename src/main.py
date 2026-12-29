from htmlpage import generate_page, deploy, generate_pages_recursive


def main():
    deploy("./static/", "./public/")
    generate_pages_recursive("./content", "./template.html", "./public")


if __name__ == "__main__":
    main()
