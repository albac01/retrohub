from drivers.local import LocalDriver
from drivers.smb import SmbDriver
from drivers.adb import AdbDriver
from models.device import Device


def create_driver(device: Device) -> LocalDriver | SmbDriver | AdbDriver:
    """Create the appropriate driver for a device."""

    match device.protocol:

        case "local":
            return LocalDriver(device)

        case "smb":
            return SmbDriver(device)

        case "adb":
            return AdbDriver(device)

        case _:
            raise ValueError(
                f"Unsupported protocol: {device.protocol}"
            )