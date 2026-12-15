from enum import Enum


class ComparisonResult(Enum):
  EQUAL = "equal"

  ONLY_LIBRARY = "only_library"
  ONLY_DEVICE = "only_device"

  LIBRARY_NEWER = "library_newer"
  DEVICE_NEWER = "device_newer"