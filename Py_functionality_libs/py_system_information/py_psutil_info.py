import psutil

ram = psutil.virtual_memory()
partitions = psutil.disk_partitions()


def print_info_about_system():
    print(f"CPU physical cores: {psutil.cpu_count(logical=False)}")
    print(f"CPU logical cores: {psutil.cpu_count(logical=True)}")
    print(f"CPU utilization: {psutil.cpu_percent(interval=1)}%")
    print(f"CPU frequency: {psutil.cpu_freq().current:.2f} MHz")
    print(f"Total RAM: {ram.total / (1024 ** 3):.2f} GB")
    print(f"Available RAM: {ram.available / (1024 ** 3):.2f} GB")
    print(f"Used RAM: {ram.used / (1024 ** 3):.2f} GB")
    print(f"RAM utilization: {ram.percent}%")

    for partition in partitions:
        try:
            usage = psutil.disk_usage(partition.mountpoint)

            print(f"\nDrive: {partition.device}")
            print(f"Mount point: {partition.mountpoint}")
            print(f"File system: {partition.fstype}")
            print(f"Total: {usage.total / (1024 ** 3):.2f} GB")
            print(f"Used: {usage.used / (1024 ** 3):.2f} GB")
            print(f"Free: {usage.free / (1024 ** 3):.2f} GB")
            print(f"Usage: {usage.percent}%")

        except PermissionError:
            continue


def main():
    print_info_about_system()


if __name__ == "__main__":
    main()
