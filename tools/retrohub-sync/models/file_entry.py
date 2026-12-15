from dataclasses import dataclass
from datetime import datetime


@dataclass
class FileEntry:
  path: str
  physical_prefix : str | None
  size: int
  modified: float
  operation: str | None = None