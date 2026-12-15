from drivers.base import Driver
from models.file_entry import FileEntry

from models.comparison import Comparison
from models.comparison_result import ComparisonResult


class Executor:

  def execute(self, 
    comparison: Comparison,
    library_driver: Driver,
    device_driver: Driver,
    library_path: str,
    device_path: str
  ):
    try:
      match comparison.result:

        case ComparisonResult.EQUAL:
          print(f"Skip: {comparison.path}")
          return

        case ComparisonResult.ONLY_LIBRARY:
          print(f"Copy Library -> Device: {comparison.path}")
          self._copy_library_to_device(
            comparison,
            library_driver,
            device_driver,
            library_path,
            device_path
          )

        case ComparisonResult.ONLY_DEVICE:
          print(f"Copy Device -> Library: {comparison.path}")
          self._copy_device_to_library(
            comparison,
            library_driver,
            device_driver,
            library_path,
            device_path
          )

        case ComparisonResult.LIBRARY_NEWER:
          print(f"Update Device: {comparison.path}")
          self._copy_library_to_device(
            comparison,
            library_driver,
            device_driver,
            library_path,
            device_path
          )

        case ComparisonResult.DEVICE_NEWER:
          print(f"Update Library: {comparison.path}")
          self._copy_device_to_library(
            comparison,
            library_driver,
            device_driver,
            library_path,
            device_path
          )
    except Exception as ex:
      print(f"ERROR: {comparison.path}")
      print(f"  {ex}")


  def _copy_device_to_library(
    self,
    comparison: Comparison,
    library_driver: Driver,
    device_driver: Driver,
    library_path: str,
    device_path: str
  ):
    print(f"DEBUG DEVICE READ:")
    print(f"  path            : {comparison.device.path}")
    print(f"  physical_prefix : {comparison.device.physical_prefix}")
    print(f"  operation       : {comparison.device.operation}")

    data = device_driver.read(comparison.device)

    print(f"DEBUG DEVICE READ RESULT:")
    print(f"  bytes           : {len(data)}")

    library_file = comparison.library

    if library_file is None:
      library_file = FileEntry(
        path=comparison.path,
        physical_prefix=None,
        size=comparison.device.size,
        modified=comparison.device.modified,
        operation=comparison.device.operation
      )

    print(f"DEBUG LIBRARY WRITE:")
    print(f"  path            : { f"(NEW) {library_file.path}" if comparison.library == None else comparison.library.path}")
    print(f"  physical_prefix : { f"(NEW) {library_file.physical_prefix}" if comparison.library == None else comparison.library.physical_prefix}")
    print(f"  operation       : { f"(NEW) {library_file.operation}" if comparison.library == None else comparison.library.operation}")
    print(f"  modified        : { f"(NEW) {library_file.modified}" if comparison.library == None else comparison.library.modified}")

    library_driver.write(
      library_file,
      data,
      comparison.device.modified
    )

    print(f"Copied Device -> Library: {comparison.path}")


  def _copy_library_to_device(
    self,
    comparison: Comparison,
    library_driver: Driver,
    device_driver: Driver,
    library_path: str,
    device_path: str
  ):

    data = library_driver.read(
      comparison.library
    )

    # Device may have a physical prefix, so we need to preserve it when copying from library to device
    physical_prefix = (
      comparison.device.physical_prefix
      if comparison.device
      else None
    )

    device_file = FileEntry(
      path=comparison.library.path,
      physical_prefix=physical_prefix,
      size=comparison.library.size,
      modified=comparison.library.modified,
      operation=comparison.library.operation
    )

    device_driver.write(
      device_file,
      data,
      comparison.library.modified
    )

    print(f"Copied Library -> Device: {comparison.path}")