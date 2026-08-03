from drivers.base import Driver


class SmbDriver(Driver):

  def list(self, path):

    print("SMB LIST")
    print(f"Host : {self.device.host}")
    print(f"Share: {self.device.share}")
    print(f"Path : {path}")