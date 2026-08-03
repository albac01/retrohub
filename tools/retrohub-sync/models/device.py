from dataclasses import dataclass

from models.paths import Paths


@dataclass
class Device:
    name: str
    protocol: str

    host: str | None
    share: str | None

    paths: Paths