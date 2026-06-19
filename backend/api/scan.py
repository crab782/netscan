from fastapi import APIRouter, Depends, BackgroundTasks, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
import time
import asyncio

from backend.database import get_db
from backend.models import Device, Scan, ScanResult
from backend.schemas import (
    ScanCreate, ScanResponse, ScanDetailResponse, 
    ScanStatusResponse, ScanResultResponse
)
from backend.services.nmap_scanner import scanner
from backend.config import get_local_network, settings

router = APIRouter(prefix="/api/scan", tags=["scan"])

_current_scan_id = None


def run_scan_task(scan_id: int, network_range: str, db_url: str):
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker
    
    engine = create_engine(db_url, connect_args={"check_same_thread": False})
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    db = SessionLocal()
    
    try:
        devices = scanner.scan_network(network_range)
        
        scan = db.query(Scan).filter(Scan.id == scan_id).first()
        if scan:
            scan.devices_found = len(devices)
            scan.status = "completed"
            scan.duration = int(time.time()) - int(scan.scan_time.timestamp())
            db.commit()
            
            for device_data in devices:
                device = db.query(Device).filter(
                    Device.mac_address == device_data.get("mac")
                ).first()
                
                if not device:
                    device = db.query(Device).filter(
                        Device.ip_address == device_data.get("ip")
                    ).first()
                
                if device:
                    device.last_seen = datetime.now()
                    device.is_online = True
                    if device_data.get("hostname"):
                        device.hostname = device_data.get("hostname")
                    if device_data.get("vendor"):
                        device.vendor = device_data.get("vendor")
                else:
                    device = Device(
                        ip_address=device_data.get("ip"),
                        mac_address=device_data.get("mac"),
                        hostname=device_data.get("hostname"),
                        vendor=device_data.get("vendor"),
                        first_seen=datetime.now(),
                        last_seen=datetime.now(),
                        is_online=True
                    )
                    db.add(device)
                    db.flush()
                
                scan_result = ScanResult(
                    scan_id=scan_id,
                    device_id=device.id,
                    ip_address=device_data.get("ip"),
                    mac_address=device_data.get("mac"),
                    hostname=device_data.get("hostname"),
                    vendor=device_data.get("vendor")
                )
                db.add(scan_result)
            
            online_ips = {d.get("ip") for d in devices}
            all_devices = db.query(Device).all()
            for dev in all_devices:
                if dev.ip_address not in online_ips:
                    dev.is_online = False
            
            db.commit()
    except Exception as e:
        scan = db.query(Scan).filter(Scan.id == scan_id).first()
        if scan:
            scan.status = "failed"
            db.commit()
    finally:
        db.close()
        global _current_scan_id
        _current_scan_id = None


@router.post("/start", response_model=ScanResponse)
async def start_scan(
    scan_data: ScanCreate = None,
    background_tasks: BackgroundTasks = None,
    db: Session = Depends(get_db)
):
    global _current_scan_id
    
    if scanner.is_scanning or _current_scan_id:
        raise HTTPException(status_code=400, detail="Scan already in progress")
    
    if scan_data is None:
        scan_data = ScanCreate()
    
    network_range = scan_data.network_range or settings.network_range or get_local_network()
    
    scan = Scan(
        scan_type=scan_data.scan_type,
        network_range=network_range,
        status="running"
    )
    db.add(scan)
    db.commit()
    db.refresh(scan)
    
    _current_scan_id = scan.id
    
    from backend.database import DATABASE_URL
    background_tasks.add_task(
        run_scan_task,
        scan.id,
        network_range,
        DATABASE_URL
    )
    
    return scan


@router.get("/status", response_model=ScanStatusResponse)
async def get_scan_status():
    return ScanStatusResponse(
        is_scanning=scanner.is_scanning or _current_scan_id is not None,
        current_scan_id=_current_scan_id,
        progress="Scanning network..." if scanner.is_scanning else None
    )


@router.get("/history", response_model=List[ScanResponse])
async def get_scan_history(
    limit: int = 20,
    offset: int = 0,
    db: Session = Depends(get_db)
):
    scans = db.query(Scan).order_by(
        Scan.scan_time.desc()
    ).offset(offset).limit(limit).all()
    return scans


@router.get("/{scan_id}", response_model=ScanDetailResponse)
async def get_scan_detail(scan_id: int, db: Session = Depends(get_db)):
    scan = db.query(Scan).filter(Scan.id == scan_id).first()
    if not scan:
        raise HTTPException(status_code=404, detail="Scan not found")
    
    results = db.query(ScanResult).filter(
        ScanResult.scan_id == scan_id
    ).all()
    
    return ScanDetailResponse(
        **{k: v for k, v in scan.__dict__.items() if not k.startswith('_')},
        results=results
    )
