import sys
from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import uvicorn
import webbrowser
import asyncio

sys.path.insert(0, str(Path(__file__).parent.parent))

from backend.database import init_db
from backend.config import settings, find_nmap
from backend.api import scan, devices, stats
from backend.services.scheduler import scan_scheduler

app = FastAPI(
    title="WiFi Scanner",
    description="Network device scanner using nmap",
    version="1.0.0"
)

app.include_router(scan.router)
app.include_router(devices.router)
app.include_router(stats.router)


@app.on_event("startup")
async def startup_event():
    init_db()
    
    try:
        find_nmap()
        print("nmap found successfully")
    except RuntimeError as e:
        print(f"Warning: {e}")
    
    if settings.scheduler_enabled:
        from backend.api.scan import run_scan_task
        scan_scheduler.set_scan_callback(lambda: None)
        scan_scheduler.start()


@app.on_event("shutdown")
async def shutdown_event():
    scan_scheduler.stop()


@app.get("/api/health")
async def health_check():
    return {"status": "ok"}


static_path = Path(__file__).parent / "static"
if static_path.exists():
    app.mount("/assets", StaticFiles(directory=static_path / "assets"), name="assets")
    
    @app.get("/")
    async def serve_index():
        return FileResponse(static_path / "index.html")
    
    @app.get("/{path:path}")
    async def serve_spa(path: str):
        file_path = static_path / path
        if file_path.exists() and file_path.is_file():
            return FileResponse(file_path)
        return FileResponse(static_path / "index.html")


def run():
    if settings.open_browser:
        asyncio.get_event_loop().call_later(
            1.0,
            lambda: webbrowser.open(f"http://localhost:{settings.server_port}")
        )
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=settings.server_port,
        log_level="info"
    )


if __name__ == "__main__":
    run()
