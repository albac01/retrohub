from pathlib import Path

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.core.settings import Settings, get_settings
from app.services.smb_service import SmbService

router = APIRouter()


def get_smb_service(settings: Settings = Depends(get_settings)) -> SmbService:
    return SmbService(settings)


class PullRequest(BaseModel):
    remote_filename: str = Field(min_length=1)
    target: str = Field(default="downloads", pattern="^(downloads|saves|states|tmp)$")


class PushRequest(BaseModel):
    local_filename: str = Field(min_length=1)
    source: str = Field(default="downloads", pattern="^(downloads|saves|states|tmp)$")
    remote_filename: str | None = None


def _target_dir(settings: Settings, bucket: str) -> Path:
    if bucket == "downloads":
        return settings.runtime_downloads
    if bucket == "saves":
        return settings.retroarch_saves
    if bucket == "states":
        return settings.retroarch_states
    return settings.poc_local_tmp


@router.get("/health")
def health(settings: Settings = Depends(get_settings)) -> dict:
    return {
        "status": "ok",
        "app": settings.poc_app_name,
        "env": settings.poc_env,
    }


@router.get("/runtime/check")
def runtime_check(settings: Settings = Depends(get_settings)) -> dict:
    paths = {
        "retroarch_root": settings.retroarch_root,
        "retroarch_saves": settings.retroarch_saves,
        "retroarch_states": settings.retroarch_states,
        "runtime_downloads": settings.runtime_downloads,
        "poc_local_tmp": settings.poc_local_tmp,
    }

    return {
        "status": "ok",
        "paths": {k: {"path": str(v), "exists": v.exists()} for k, v in paths.items()},
    }


@router.get("/smb/list")
def smb_list(service: SmbService = Depends(get_smb_service)) -> dict:
    try:
        files = service.list_files()
        return {"status": "ok", "count": len(files), "entries": files}
    except Exception as exc:
        raise HTTPException(status_code=500, detail={"code": "SMB_LIST_ERROR", "reason": str(exc)})


@router.post("/smb/pull")
def smb_pull(
    payload: PullRequest,
    settings: Settings = Depends(get_settings),
    service: SmbService = Depends(get_smb_service),
) -> dict:
    try:
        local_dir = _target_dir(settings, payload.target)
        local_file = service.pull_file(payload.remote_filename, local_dir)
        return {
            "status": "ok",
            "remote_filename": payload.remote_filename,
            "local_path": str(local_file),
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail={"code": "SMB_PULL_ERROR", "reason": str(exc)})


@router.post("/smb/push")
def smb_push(
    payload: PushRequest,
    settings: Settings = Depends(get_settings),
    service: SmbService = Depends(get_smb_service),
) -> dict:
    try:
        base_dir = _target_dir(settings, payload.source)
        local_file = base_dir / payload.local_filename
        remote_path = service.push_file(local_file, payload.remote_filename)
        return {
            "status": "ok",
            "local_path": str(local_file),
            "remote_path": remote_path,
        }
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail={"code": "LOCAL_FILE_NOT_FOUND", "reason": str(exc)})
    except Exception as exc:
        raise HTTPException(status_code=500, detail={"code": "SMB_PUSH_ERROR", "reason": str(exc)})