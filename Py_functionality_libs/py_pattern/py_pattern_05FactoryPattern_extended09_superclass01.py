class WriteDevice:
    def __init__(self, type, price):
        self.type = type
        self.price = price

    def main_action(self) -> str:
        return "It writes some way"


class Pencil(WriteDevice):
    def __init__(self):
        super().__init__(type="pencil", price=5)

    def main_action(self) -> str:
        return "It writes by grafit"


class Pen(WriteDevice):

    def __init__(self):
        super().__init__(type="pen", price=3)

    def main_action(self) -> str:
        return "It writes by ink"

    def self_introduction(self):
        return f"I am a {self.type}"


class Chalk(WriteDevice):
    def __init__(self):
        super().__init__(type="chalk", price=1)

    def main_action(self) -> str:
        return "It writes by calcium"


class FactoryWriteDevice:

    @staticmethod
    def select_type_to_write(type_device: str):
        if type_device == "pencil":
            return Pencil()
        if type_device == "pen":
            return Pen()
        if type_device == "chalk":
            return Chalk()
        else:
            print("Wrong type is selected")


def main():
    factory_writer = FactoryWriteDevice()
    first_device = factory_writer.select_type_to_write("pen")
    second_device = factory_writer.select_type_to_write("pencil")
    print(first_device.main_action())
    print(first_device.self_introduction())
    print(first_device.type)
    print(first_device.price)
    print(second_device.price)
    print(second_device.main_action())


if __name__ == "__main__":
    main()
