# Script demonstrates that
# Python evaluates function arguments !!! before!!! calling the function.
# it is named as


def load_value():
    print("Load value prints")
    return "USD"


def main():
    currency_dict = {"currency": "EUR"}
    print(
        f"existing key - default value SUI is ignored:"
        " and Python returns the value of key: "
        f'{currency_dict.get("currency", "SUI")}'
    )
    # Python dict.get() returns default value if key doesn't exist
    # dictionary.get(key, default_value)
    print(
        f"not existing key - default value SUI is used:"
        f'{currency_dict.get("reserve_currency", "SUI")}'
    )
    # Python evaluates function arguments !!! before!!! calling the function.
    print(currency_dict.get("currency", load_value()))
    print(
        f"not existing key - the return value of the default function is used:"
        f' {currency_dict.get("new_currency", load_value())}'
    )


if __name__ == "__main__":
    main()
