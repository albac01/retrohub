#!/usr/bin/env python3

import sys

from datetime import datetime
from zoneinfo import ZoneInfo

from config import load_devices
from drivers.factory import create_driver
from models.device import Device
from comparator import Comparator
from executor import Executor


def show_device(device: Device):

  driver = create_driver(device)

  print(f"Device   : {device.name}")
  print(f"Protocol : {device.protocol}")
  print(f"Driver   : {driver.__class__.__name__}")
  print(f"Host     : {device.host}")
  print(f"Share    : {device.share}")
  print(f"Saves    : {device.paths.saves}")
  print(f"States   : {device.paths.states}")
  print("-" * 40)


def format_instant(
  instant: float,
  timezone: str = "UTC"
) -> str:

  return datetime.fromtimestamp(
    instant,
    tz=ZoneInfo(timezone)
  ).strftime("%Y-%m-%d %H:%M:%S %Z")


def list_files(device: Device, category: str):

  driver = create_driver(device)

  if category == "saves":
    files = driver.list(device.paths.saves, operation=category)

  elif category == "states":
    files = driver.list(device.paths.states, operation=category)

  elif category == "all":
    files = driver.list(device.paths.saves, operation="saves")
    files += driver.list(device.paths.states, operation="states")

  else:
    print(f"Unknown category: {category}")
    return

  if not files:
    return

  for file in files:
    print(
      f"{format_instant(file.modified, 'America/Bogota')}  "
      f"{file.physical_prefix or '-':<10}  "
      f"{file.size:>10}  "
      f"{file.path}"
    )


def command_devices(devices: dict[str, Device]):

  print("Registered devices:\n")

  for device in devices.values():
    show_device(device)


def command_info(args: list[str], devices: dict[str, Device]):

  if len(args) < 2:
    print("Usage:")
    print("  python sync.py info <device>")
    return

  device = devices.get(args[1])

  if device is None:
    print(f"Device '{args[1]}' not found.")
    return

  show_device(device)


def command_list(args: list[str], devices: dict[str, Device]):

  if len(args) < 3:
    print("Usage:")
    print("  python sync.py list <device> <saves|states>")
    return

  device = devices.get(args[1])

  if device is None:
    print(f"Device '{args[1]}' not found.")
    return

  list_files(
    device,
    args[2]
  )


def command_compare(args: list[str], devices: dict[str, Device]):

  if len(args) < 3:
    print("Usage:")
    print("  python sync.py compare <device> <saves|states>")
    return

  device = devices.get(args[1])

  if device is None:
    print(f"Device '{args[1]}' not found.")
    return

  library = devices["albac-server"]

  library_driver = create_driver(library)
  device_driver = create_driver(device)

  if args[2] == "saves":
    library_files = library_driver.list(library.paths.saves, operation="saves")
    device_files = device_driver.list(device.paths.saves, operation="saves")

  elif args[2] == "states":
    library_files = library_driver.list(library.paths.states, operation="states")
    device_files = device_driver.list(device.paths.states, operation="states")

  elif args[2] == "all":
    library_files = library_driver.list(library.paths.saves, operation="saves")
    library_files += library_driver.list(library.paths.states, operation="states")

    device_files = device_driver.list(device.paths.saves, operation="saves")
    device_files += device_driver.list(device.paths.states, operation="states")

  else:
    print(f"Unknown category: {args[2]}")
    return

  comparator = Comparator()

  comparisons = comparator.compare(
    library_files,
    device_files
  )

  for comparison in comparisons:

    print(comparison.path)

    print(
      f"  Library : "
      f"{format_instant(comparison.library.modified, 'America/Bogota') if comparison.library else '-'}"
    )

    print(
      f"  Device  : "
      f"{format_instant(comparison.device.modified, 'America/Bogota') if comparison.device else '-'}"
    )

    print(
      f"  Result  : "
      f"{comparison.result.name}"
    )

    print()


def command_read(args: list[str], devices: dict[str, Device]):

  if len(args) < 3:
    print("Usage:")
    print("  python sync.py read <device> <path>")
    return

  device = devices.get(args[1])

  if device is None:
    print(f"Device '{args[1]}' not found.")
    return

  driver = create_driver(device)

  data = driver.read(args[2])

  print(f"Bytes: {len(data)}")


def command_write_test(args: list[str], devices: dict[str, Device]):

  if len(args) < 2:
    print("Usage:")
    print("  python sync.py write-test <device>")
    return

  device = devices.get(args[1])

  if device is None:
    print(f"Device '{args[1]}' not found.")
    return

  driver = create_driver(device)

  driver.write(
    "retroarch/saves/test.txt",
    b"RetroHub Test\n"
  )

  print("Done.")


def command_execute(args: list[str], devices: dict[str, Device]):

  if len(args) < 3:
    print("Usage:")
    print("  python sync.py execute <device> <saves|states>")
    return

  device = devices.get(args[1])

  operation = args[2]

  if device is None:
    print(f"Device '{args[1]}' not found.")
    return

  library = devices["albac-server"]

  library_driver = create_driver(library)
  device_driver = create_driver(device)

  if operation == "saves":
    library_files = library_driver.list(library.paths.saves, operation="saves")
    device_files = device_driver.list(device.paths.saves, operation="saves")
    library_path = library.paths.saves
    device_path = device.paths.saves

  elif operation == "states":
    library_files = library_driver.list(library.paths.states, operation="states")
    device_files = device_driver.list(device.paths.states, operation="states")
    library_path = library.paths.states
    device_path = device.paths.states

  else:
    print(f"Unknown category: {operation}")
    return

  comparator = Comparator()

  comparisons = comparator.compare(
    library_files,
    device_files, 
  )

  executor: Executor = Executor()

  for comparison in comparisons:

    executor.execute(
      comparison,
      library_driver,
      device_driver,
      library_path,
      device_path
    )


def main():

  args = sys.argv[1:]

  print("RetroHub Sync")
  print("=" * 40)

  devices = load_devices()

  if not args:
    print("Usage:")
    print("  python sync.py devices")
    print("  python sync.py info <device>")
    print("  python sync.py list <device> <saves|states|all>")
    print("  python sync.py compare <device> <saves|states|all>")
    print("  python sync.py execute <device> <saves|states>")
    return

  match args[0]:

    case "devices":
      command_devices(devices)

    case "info":
      command_info(args, devices)

    case "list":
      command_list(args, devices)

    case "compare":
      command_compare(args, devices)

    case "read":
      command_read(args, devices)

    case "write-test":
      command_write_test(args, devices)

    case "execute":
      command_execute(args, devices)

    case _:
      print(f"Unknown command: {args[0]}")


if __name__ == "__main__":
  main()