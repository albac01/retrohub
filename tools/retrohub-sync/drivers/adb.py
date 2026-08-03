from drivers.base import Driver


class AdbDriver(Driver):

    def list(self, path):

        print("ADB LIST")
        print(f"Path : {path}")