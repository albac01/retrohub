import os

from datetime import datetime, timezone
from pathlib import Path

from drivers.base import Driver
from models.file_entry import FileEntry


class LocalDriver(Driver):

  def list(
    self,
    path: str,
    operation: str = None
  ) -> list[FileEntry]:

    self.root = Path(path)
    
    files = []

    self._walk(
      self.root,
      self.root,
      files,
      operation
    )

    return sorted(files, key=lambda f: f.path)
  

  def _walk(
    self,
    directory: Path,
    root: Path,
    files: list[FileEntry],
    operation: str
  ):

    if not directory.exists():
      return

    for entry in directory.iterdir():

      if entry.is_dir():
        self._walk(entry, root, files, operation)
        continue

      stat = entry.stat()

      files.append(
        FileEntry(
          path=str(entry.relative_to(root)),
          physical_prefix=None,
          size=stat.st_size,
          modified = stat.st_mtime,
          operation=operation
        )
      )


  def read(self, file: FileEntry) -> bytes:

    path = self.root / file.path

    return path.read_bytes()


  def write(
    self, 
    file: FileEntry, 
    data: bytes,
    modified: float
  ) -> None:

    print("DEBUG LOCAL WRITE:")
    print(f"  root            : {self.root}")
    print(f"  file.path       : {file.path}")
    print(f"  physical_prefix : {file.physical_prefix}")
    print(f"  operation       : {file.operation}")
    
    path = self.root / file.path

    path.parent.mkdir(
      parents=True,
      exist_ok=True
    )

    print(f"  DESTINATION     : {path}")
    print(f"  BYTES           : {len(data)}")

    path.write_bytes(data)
    os.utime(
      path,
      (modified, modified)
    )

