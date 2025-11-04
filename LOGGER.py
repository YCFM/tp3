from abc import ABC, abstractmethod

# Abstraction
class ILogger(ABC):
    @abstractmethod
    def log(self, message):
        pass


# Concrete Implementations
class FileLogger(ILogger):
    def log(self, message):
        print(f"Logging to file: {message}")


class DatabaseLogger(ILogger):
    def log(self, message):
        print(f"Logging to database: {message}")


# High-Level Module depending on the abstraction
class Application:
    def __init__(self, logger: ILogger):
        self.logger = logger

    def start(self):
        self.logger.log("Application started")


# Client Code
if __name__ == '__main__':
    # Using File Logger
    file_logger = FileLogger()
    app1 = Application(file_logger)
    app1.start()

    # Using Database Logger
    db_logger = DatabaseLogger()
    app2 = Application(db_logger)
    app2.start()
