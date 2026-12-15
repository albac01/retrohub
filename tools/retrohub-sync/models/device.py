from dataclasses import dataclass

from models.paths import Paths


@dataclass
class Device:
    name: str
    protocol: str

    host: str | None
    share: str | None
    saves_share: str | None
    states_share: str | None

    username: str | None
    password: str | None

    paths: Paths