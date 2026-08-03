from drivers.base import Driver
from pathlib import Path

class LocalDriver(Driver):

  def list(self, path):

    print("LOCAL LIST")
    print(f"Path : {path}")

    directory = Path(path)

    if not directory.exists():
      print("Path does not exist.")
      return

    for item in sorted(directory.iterdir()):
      print(item.name)