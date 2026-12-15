from abc import ABC, abstractmethod
from models.file_entry import FileEntry
from models.device import Device


class Driver(ABC):
  """Base class for every synchronization driver."""

  def __init__(self, device: Device):
    self.device = device

  @abstractmethod
  def list(self, path: str, operation: str = None) -> list[FileEntry]:
    """List files in a path."""
    pass

  @abstractmethod
  def read(self, file: FileEntry) -> bytes:
    pass

  @abstractmethod
  def write(
    self, 
    file: FileEntry, 
    data: bytes,
    modified: float
  ) -> None:
    pass