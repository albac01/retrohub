from pathlib import Path
from models.device import Device
from models.paths import Paths
import yaml


BASE_DIR = Path(__file__).resolve().parent
DEVICES_FILE = BASE_DIR / "devices.yaml"


def load_devices() -> dict[str, Device]:
  """Load registered devices."""

  with DEVICES_FILE.open("r", encoding="utf-8") as f:
    config = yaml.safe_load(f)

  devices = {}

  for name, data in config.get("devices", {}).items():
    devices[name] = Device(
      name=name,
      protocol=data["protocol"],

      host=data.get("host"),
      share=data.get("share"),
      saves_share=data.get("saves_share"),
      states_share=data.get("states_share"),

      username=data.get("username"),
      password=data.get("password"),

      paths=Paths(
        saves=data["paths"]["saves"],
        states=data["paths"]["states"],
      ),
    )

  return devices