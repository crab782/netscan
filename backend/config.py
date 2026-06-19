from pathlib import Path
from pydantic_settings import BaseSettings
from typing import Optional
import platform


class Settings(BaseSettings):
    nmap_path: Optional[str] = None
    network_range: Optional[str] = None
    server_port: int = 8000
    open_browser: bool = True
    scheduler_enabled: bool = False
    scheduler_cron: str = "0 */2 * * *"
    database_path: str = "wifiscan.db"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()


def find_nmap() -> Path:
    import shutil
    
    if settings.nmap_path:
        path = Path(settings.nmap_path)
        if path.exists():
            return path
    
    nmap_exe = shutil.which("nmap")
    if nmap_exe:
        return Path(nmap_exe)
    
    system = platform.system()
    if system == "Windows":
        common_paths = [
            Path(r"C:\Program Files\Nmap\nmap.exe"),
            Path(r"C:\Program Files (x86)\Nmap\nmap.exe"),
        ]
    elif system == "Darwin":
        common_paths = [
            Path("/usr/local/bin/nmap"),
            Path("/opt/homebrew/bin/nmap"),
            Path("/usr/bin/nmap"),
        ]
    else:
        common_paths = [
            Path("/usr/bin/nmap"),
            Path("/usr/local/bin/nmap"),
        ]
    
    for path in common_paths:
        if path.exists():
            return path
    
    raise RuntimeError(
        "nmap not found. Please install nmap or specify path in config."
    )


def get_local_network() -> str:
    import socket
    
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        
        parts = local_ip.split(".")
        return f"{parts[0]}.{parts[1]}.{parts[2]}.0/24"
    except Exception:
        return "192.168.1.0/24"
