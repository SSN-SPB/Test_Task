import logging


class Logger:
    # def __init__(self, name="Pytest log"):
    #     self.logger = logging.getLogger(name)
    #     if not self.logger.handlers:
    #         self.logger.setLevel(logging.DEBUG)
    #         handler = logging.StreamHandler()
    #         handler.setLevel(logging.DEBUG)
    #         formatter = logging.Formatter(
    #             "%(asctime)s - %(name)s - %(filename)s - %(levelname)s - %(message)s"
    #         )
    #         handler.setFormatter(formatter)
    #         self.logger.addHandler(handler)

    def __init__(self, name="Flask Web log"):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)

    def info(self, message):
        self.logger.info(message, stacklevel=2)

    def warning(self, message):
        self.logger.warning(message, stacklevel=2)

    def error(self, message):
        self.logger.error(message, stacklevel=2)

    def debug(self, message):
        self.logger.debug(message, stacklevel=2)
