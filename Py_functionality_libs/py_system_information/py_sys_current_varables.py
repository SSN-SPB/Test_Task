import sys


def print_info_about_system():
    print(dir(sys))
    print(sys.version_info)
    print(sys.version)
    print(sys.platform)
    print(sys.maxsize)


def main():
    print_info_about_system()
    # print(property.__doc__)


if __name__ == "__main__":
    main()
