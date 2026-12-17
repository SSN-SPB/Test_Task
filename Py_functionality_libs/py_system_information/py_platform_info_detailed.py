import platform
import socket
from datetime import datetime

import psutil


def get_pc_information():

    print("=" * 50)
    print("SYSTEM INFORMATION")
    print("=" * 50)

    # OS information
    print("\n--- Operating System ---")
    print(f"OS: {platform.system()} {platform.release()}")
    print(f"Version: {platform.version()}")
    print(f"Architecture: {platform.architecture()[0]}")
    print(f"Hostname: {socket.gethostname()}")
    print(f"Python: {platform.python_version()}")

    # CPU information
    print("\n--- Processor ---")
    print(f"Processor: {platform.processor()}")
    print(f"Physical cores: {psutil.cpu_count(logical=False)}")
    print(f"Logical cores: {psutil.cpu_count(logical=True)}")
    print(f"CPU usage: {psutil.cpu_percent(interval=1)}%")

    # RAM information
    print("\n--- Memory ---")
    ram = psutil.virtual_memory()

    print(f"Total: {ram.total / 1024**3:.2f} GB")
    print(f"Available: {ram.available / 1024**3:.2f} GB")
    print(f"Used: {ram.used / 1024**3:.2f} GB")
    print(f"Usage: {ram.percent}%")

    # Disk information
    print("\n--- Disk Information ---")

    for partition in psutil.disk_partitions():
        try:
            usage = psutil.disk_usage(partition.mountpoint)

            print(f"\nDrive: {partition.device}")
            print(f"Total: {usage.total / 1024**3:.2f} GB")
            print(f"Free: {usage.free / 1024**3:.2f} GB")
            print(f"Usage: {usage.percent}%")

        except PermissionError:
            continue

    # System uptime
    print("\n--- System Uptime ---")

    boot_time = datetime.fromtimestamp(psutil.boot_time())
    uptime = datetime.now() - boot_time

    print(f"Last boot: {boot_time}")
    print(f"Uptime: {uptime}")


if __name__ == "__main__":
    get_pc_information()
