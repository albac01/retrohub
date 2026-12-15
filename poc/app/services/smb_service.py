from pathlib import Path

import smbclient

from app.core.settings import Settings


class SmbService:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self._registered = False

    def _ensure_session(self) -> None:
        if self._registered:
            return

        smbclient.register_session(
            server=self.settings.smb_server,
            username=self.settings.smb_username,
            password=self.settings.smb_password,
            port=self.settings.smb_port,
        )
        self._registered = True

    def _remote_path(self, name: str | None = None) -> str:
        base = self.settings.smb_full_path
        if not name:
            return base
        clean_name = name.replace("/", "\\").strip("\\")
        return f"{base}\\{clean_name}"

    def list_files(self) -> list[str]:
        self._ensure_session()
        entries = smbclient.listdir(self._remote_path())
        return sorted(entries)

    def pull_file(self, remote_filename: str, local_dir: Path) -> Path:
        self._ensure_session()

        local_dir.mkdir(parents=True, exist_ok=True)
        source = self._remote_path(remote_filename)
        target = local_dir / Path(remote_filename).name

        with smbclient.open_file(source, mode="rb") as src:
            with open(target, "wb") as dst:
                dst.write(src.read())

        return target

    def push_file(self, local_file: Path, remote_filename: str | None = None) -> str:
        self._ensure_session()

        if not local_file.exists() or not local_file.is_file():
            raise FileNotFoundError(str(local_file))

        final_name = remote_filename or local_file.name
        destination = self._remote_path(final_name)

        with open(local_file, "rb") as src:
            with smbclient.open_file(destination, mode="wb") as dst:
                dst.write(src.read())

        return destination