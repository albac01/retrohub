# Arquitectura

## Componentes

### RetroLibrary

Biblioteca maestra que almacena:

- ROMs
- BIOS
- Saves
- Save States
- Cheats
- Playlists
- Metadata

### Backend

Aplicación desarrollada con FastAPI responsable de:

- Sincronización.
- Catálogo.
- Gestión de usuarios.
- API REST.

### Cliente Android

Aplicación encargada de:

- Sincronizar antes de iniciar RetroArch.
- Descargar ROMs.
- Sincronizar el progreso.
- Lanzar RetroArch.

### RetroArch

Frontend oficial del proyecto.

## Acceso

### Windows

Acceso directo mediante SMB.

### macOS

Acceso directo mediante SMB.

### Android

Acceso mediante el Backend y sincronización local.