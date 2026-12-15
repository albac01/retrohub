from drivers.base import Driver


class AdbDriver(Driver):

  def list(self, path) -> list[str]:

    print("ADB LIST")
    print(f"Path : {path}")

    return []


  def read(self, file: FileEntry) -> bytes:
    raise NotImplementedError(
      "ADB read is not implemented yet"
    )
    

  def write(
    self,
    file: FileEntry,
    data: bytes,
    modified: float
  ) -> None:
    raise NotImplementedError(
      "ADB write is not implemented yet"
    )