import subprocess
import tempfile
import os

from datetime import datetime, timezone
from pathlib import Path

from drivers.base import Driver
from models.file_entry import FileEntry


class SmbDriver(Driver):

  def list(self, path: str, operation: str = None) -> list[FileEntry]:

    files = []

    self._walk(
      path,
      "",
      files,
      operation
    )

    return sorted(files, key=lambda f: f.path)


  def _get_share(self, operation: str) -> str:

    if operation == "saves" and self.device.saves_share != "NA":
      return self.device.saves_share

    if operation == "states" and self.device.states_share != "NA":
      return self.device.states_share

    return self.device.share


  def _mkdirs(self, directory: str, share: str) -> None:
    if not directory or directory == ".":
      return

    current = ""

    for part in Path(directory).parts:

      current = (
        part
        if not current
        else f"{current}/{part}"
      )

      command = [
        "smbclient",
        f"//{self.device.host}/{share}",
        "-U",
        f"{self.device.username}%{self.device.password}",
        "-c",
        f'mkdir "{current}"'
      ]

      subprocess.run(
        command,
        capture_output=True,
        text=True
      )
  

  def _walk(
    self,
    directory: str,
    relative: str,
    files: list[FileEntry],
    operation: str
  ):

    command = [
      "smbclient",
      f"//{self.device.host}/{self._get_share(operation)}",
      "-U",
      f"{self.device.username}%{self.device.password}",
      "-c",
      f'cd "{directory}"; ls'
    ]

    result = subprocess.run(
      command,
      text=True,
      capture_output=True,
      env={
        **os.environ,
        "TZ": "UTC"
      }
    )

    if result.returncode != 0:
      print(result.stderr)
      return

    for line in result.stdout.splitlines():
      if not line.strip():
        continue

      if "blocks of size" in line:
        continue

      parts = line.split()

      if len(parts) < 7:
        continue

      name = " ".join(parts[:-7])

      if name in (".", ".."):
        continue

      entry_type = parts[-7]
      size = int(parts[-6])

      modified = datetime.strptime(
        " ".join(parts[-5:]),
        "%a %b %d %H:%M:%S %Y"
      ).replace(
        tzinfo=timezone.utc
      ).timestamp()

      if entry_type == "D":
        self._walk(
          f"{directory}/{name}",
          f"{relative}/{name}" if relative else name,
          files,
          operation
        )

        continue

      relative_path = f"{relative}/{name}" if relative else name

      parts = relative_path.split("/")

      if len(parts) == 3:
        physical_prefix = parts[0]
        relative_path = "/".join(parts[1:])
      else:
        physical_prefix = None

      files.append(
        FileEntry(
          path=relative_path,
          physical_prefix=physical_prefix,
          size=size,
          modified=modified,
          operation=operation
        )
      )


  def read(self, file: FileEntry) -> bytes:
    path = file.path

    if file.physical_prefix:
      path = f"{file.physical_prefix}/{path}"

    if file.operation == "states":
      path = f"{self.device.paths.states}/{path}"

    elif file.operation == "saves":
      path = f"{self.device.paths.saves}/{path}"

    with tempfile.TemporaryDirectory() as temp:

      destination = Path(temp) / Path(path).name

      command = [
        "smbclient",
        f"//{self.device.host}/{self._get_share(file.operation)}",
        "-U",
        f"{self.device.username}%{self.device.password}",
        "-c",
        f'get "{path}" "{destination}"'
      ]

      result = subprocess.run(
        command,
        capture_output=True,
        text=True
      )

      if result.returncode != 0:
        raise RuntimeError(result.stderr)

      return destination.read_bytes()


  def write(
    self, 
    file: FileEntry, 
    data: bytes,
    modified: float
  ) -> None:

    path = file.path

    if file.physical_prefix:
      path = f"{file.physical_prefix}/{path}"

    if file.operation == "saves":
      path = f"{self.device.paths.saves}/{path}"

    elif file.operation == "states":
      path = f"{self.device.paths.states}/{path}"

    with tempfile.TemporaryDirectory() as temp:

      source = Path(temp) / Path(path).name

      source.write_bytes(data)

      share = self._get_share(file.operation)
      
      self._mkdirs(
        str(Path(path).parent),
        share
      )

      command = [
        "smbclient",
        f"//{self.device.host}/{share}",
        "-U",
        f"{self.device.username}%{self.device.password}",
        "-c",
        f'put "{source}" "{path}"'
      ]

      result = subprocess.run(
        command,
        capture_output=True,
        text=True
      )

      if result.returncode != 0:
        raise RuntimeError(result.stderr)

      timestamp = datetime.fromtimestamp(
        modified,
        tz=timezone.utc
      ).strftime("%Y:%m:%d-%H:%M:%S")
      
      command = [
        "smbclient",
        f"//{self.device.host}/{share}",
        "-U",
        f"{self.device.username}%{self.device.password}",
        "-c",
        (
          f'utimes "{path}" '
          f'-1 -1 {timestamp} -1'
        )
      ]

      result = subprocess.run(
        command,
        capture_output=True,
        text=True
      )

      if result.returncode != 0:
        raise RuntimeError(result.stderr)

