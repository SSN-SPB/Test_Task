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

    def __init__(self, name="Pytest log"):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)

    def info(self, message):
        self.logger.info(message)

    def warning(self, message):
        self.logger.warning(message)

    def error(self, message):
        self.logger.error(message)

    def debug(self, message):
        self.logger.debug(message)
