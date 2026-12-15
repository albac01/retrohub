from dataclasses import dataclass
from models.file_entry import FileEntry
from models.comparison_result import ComparisonResult

@dataclass
class Comparison:
  path: str

  library: FileEntry | None
  device: FileEntry | None

  result: ComparisonResult