import platform
import socket


def print_info_about_system():
    print(f"System: {platform.system()}")
    print(f"OS version: {platform.version()}")
    print(f"OS release: {platform.release()}")
    print(f"Architecture: {platform.architecture()[0]}")
    print(f"Machine: {platform.machine()}")
    print(f"Processor: {platform.processor()}")
    print(f"Hostname: {socket.gethostname()}")
    print(f"Python version: {platform.python_version()}")


def main():
    print_info_about_system()
    # print(property.__doc__)


if __name__ == "__main__":
    main()
