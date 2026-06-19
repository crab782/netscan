from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List


class DeviceBase(BaseModel):
    ip_address: str
    mac_address: Optional[str] = None
    hostname: Optional[str] = None
    vendor: Optional[str] = None
    notes: Optional[str] = None


class DeviceCreate(DeviceBase):
    pass


class DeviceUpdate(BaseModel):
    notes: Optional[str] = None
    hostname: Optional[str] = None


class DeviceResponse(DeviceBase):
    id: int
    first_seen: datetime
    last_seen: datetime
    is_online: bool

    class Config:
        from_attributes = True


class ScanBase(BaseModel):
    scan_type: str = "manual"
    network_range: Optional[str] = None


class ScanCreate(ScanBase):
    pass


class ScanResponse(BaseModel):
    id: int
    scan_time: datetime
    scan_type: str
    network_range: Optional[str]
    devices_found: int
    duration: Optional[int]
    status: str

    class Config:
        from_attributes = True


class ScanResultBase(BaseModel):
    ip_address: str
    mac_address: Optional[str] = None
    hostname: Optional[str] = None
    vendor: Optional[str] = None


class ScanResultResponse(ScanResultBase):
    id: int
    scan_id: int
    device_id: Optional[int]

    class Config:
        from_attributes = True


class ScanDetailResponse(ScanResponse):
    results: List[ScanResultResponse]


class ScanStatusResponse(BaseModel):
    is_scanning: bool
    current_scan_id: Optional[int] = None
    progress: Optional[str] = None


class StatsOverviewResponse(BaseModel):
    total_devices: int
    online_devices: int
    total_scans: int
    last_scan_time: Optional[datetime]


class DeviceTrendItem(BaseModel):
    date: str
    count: int


class StatsTrendResponse(BaseModel):
    data: List[DeviceTrendItem]
