from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=True,
        extra="ignore",
    )

    poc_app_name: str = Field(default="RetroHub SMB POC", alias="POC_APP_NAME")
    poc_env: str = Field(default="dev", alias="POC_ENV")

    smb_server: str = Field(alias="SMB_SERVER")
    smb_share: str = Field(alias="SMB_SHARE")
    smb_username: str = Field(alias="SMB_USERNAME")
    smb_password: str = Field(alias="SMB_PASSWORD")
    smb_port: int = Field(default=445, alias="SMB_PORT")
    smb_base_path: str = Field(alias="SMB_BASE_PATH")

    retroarch_root: Path = Field(alias="RETROARCH_ROOT")
    retroarch_saves: Path = Field(alias="RETROARCH_SAVES")
    retroarch_states: Path = Field(alias="RETROARCH_STATES")
    retroarch_downloads: Path | None = Field(default=None, alias="RETROARCH_DOWNLOADS")
    poc_local_tmp: Path = Field(alias="POC_LOCAL_TMP")

    @property
    def smb_base_unc(self) -> str:
        return f"\\\\{self.smb_server}\\{self.smb_share}"

    @property
    def smb_full_path(self) -> str:
        normalized = self.smb_base_path.replace("/", "\\").strip("\\")
        return f"{self.smb_base_unc}\\{normalized}" if normalized else self.smb_base_unc

    @property
    def runtime_downloads(self) -> Path:
        if self.retroarch_downloads:
            return self.retroarch_downloads
        return self.retroarch_root / "downloads"


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()  # pyright: ignore[reportCallIssue]