#!/usr/bin/env python3

from config import load_devices
from drivers.factory import create_driver
import sys


def show_device(device):

  driver = create_driver(device)

  print(f"Device   : {device.name}")
  print(f"Protocol : {device.protocol}")
  print(f"Driver   : {driver.__class__.__name__}")
  print(f"Host     : {device.host}")
  print(f"Share    : {device.share}")
  print(f"Saves    : {device.paths.saves}")
  print(f"States   : {device.paths.states}")
  print("-" * 40)


def list_files(device, category):

  driver = create_driver(device)

  if category == "saves":
      driver.list(device.paths.saves)
      return

  if category == "states":
      driver.list(device.paths.states)
      return

  print(f"Unknown category: {category}")


def main():

  args = sys.argv[1:]

  print("RetroHub Sync")
  print("=" * 40)

  devices = load_devices()

  if not args:
    print("Usage:")
    print("  python sync.py devices")
    print("  python sync.py info <device>")
    return

  command = args[0]


  if command == "devices":

    print("Registered devices:\n")

    for device in devices.values():
      show_device(device)

    return


  if command == "info":

      if len(args) < 2:
        print("Usage:")
        print("  python sync.py info <device>")
        return

      name = args[1]

      device = devices.get(name)

      if device is None:
        print(f"Device '{name}' not found.")
        return

      show_device(device)
      return


  if command == "list":

    if len(args) < 3:
      print("Usage:")
      print("  python sync.py list <device> <saves|states>")
      return

    name = args[1]
    category = args[2]

    device = devices.get(name)

    if device is None:
      print(f"Device '{name}' not found.")
      return

    list_files(device, category)
    return

  print(f"Unknown command: {command}")


if __name__ == "__main__":
    main()