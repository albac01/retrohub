from models.comparison import Comparison
from models.comparison_result import ComparisonResult
from models.file_entry import FileEntry


class Comparator:

  def compare(
    self,
    library: list[FileEntry],
    device: list[FileEntry]
  ) -> list[Comparison]:

    library_index = {
      file.path: file
      for file in library
    }

    device_index = {
      file.path: file
      for file in device
    }

    paths = sorted(
      set(library_index.keys()) |
      set(device_index.keys())
    )

    comparisons = []

    for path in paths:

      library_file = library_index.get(path)
      device_file = device_index.get(path)

      if library_file is None:
        result = ComparisonResult.ONLY_DEVICE

      elif device_file is None:
        result = ComparisonResult.ONLY_LIBRARY

      else:

        library_modified = int(library_file.modified)
        device_modified = int(device_file.modified)

        if library_modified > device_modified:
          result = ComparisonResult.LIBRARY_NEWER

        elif device_modified > library_modified:
          result = ComparisonResult.DEVICE_NEWER

        else:
          result = ComparisonResult.EQUAL

      comparisons.append(
        Comparison(
          path=path,
          library=library_file,
          device=device_file,
          result=result
        )
      )

    return comparisons