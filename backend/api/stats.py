from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta

from backend.database import get_db
from backend.models import Device, Scan
from backend.schemas import StatsOverviewResponse, StatsTrendResponse, DeviceTrendItem

router = APIRouter(prefix="/api/stats", tags=["stats"])


@router.get("/overview", response_model=StatsOverviewResponse)
async def get_overview(db: Session = Depends(get_db)):
    total_devices = db.query(func.count(Device.id)).scalar() or 0
    online_devices = db.query(func.count(Device.id)).filter(
        Device.is_online == True
    ).scalar() or 0
    total_scans = db.query(func.count(Scan.id)).scalar() or 0
    
    last_scan = db.query(Scan).order_by(Scan.scan_time.desc()).first()
    last_scan_time = last_scan.scan_time if last_scan else None
    
    return StatsOverviewResponse(
        total_devices=total_devices,
        online_devices=online_devices,
        total_scans=total_scans,
        last_scan_time=last_scan_time
    )


@router.get("/trend", response_model=StatsTrendResponse)
async def get_trend(days: int = 7, db: Session = Depends(get_db)):
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    
    scans = db.query(Scan).filter(
        Scan.scan_time >= start_date,
        Scan.scan_time <= end_date,
        Scan.status == "completed"
    ).order_by(Scan.scan_time).all()
    
    daily_data = {}
    for scan in scans:
        date_str = scan.scan_time.strftime("%Y-%m-%d")
        if date_str not in daily_data:
            daily_data[date_str] = scan.devices_found
        else:
            daily_data[date_str] = max(daily_data[date_str], scan.devices_found)
    
    result = []
    current_date = start_date
    while current_date <= end_date:
        date_str = current_date.strftime("%Y-%m-%d")
        result.append(DeviceTrendItem(
            date=date_str,
            count=daily_data.get(date_str, 0)
        ))
        current_date += timedelta(days=1)
    
    return StatsTrendResponse(data=result)
