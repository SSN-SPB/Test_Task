# time.monotonic() returns the value (in fractional seconds)
# of a monotonic clock, i.e. a clock that cannot go backwards.
# The clock is not affected by system clock updates.
# The reference point of the returned value is undefined,
# so that only the difference between
# the results of consecutive calls is valid.
# It is useful for measuring elapsed time, as it is guaranteed
# to be monotonic and not subject to adjustments by the system clock.

import time


def main():
    starting_time = time.monotonic()
    time.sleep(3)
    duration = time.monotonic() - starting_time
    print(f"duration is {duration} sec")


if __name__ == "__main__":
    main()
