from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from backend.database import Base


class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    ip_address = Column(String(45), index=True)
    mac_address = Column(String(17), index=True, nullable=True)
    hostname = Column(String(255), nullable=True)
    vendor = Column(String(255), nullable=True)
    first_seen = Column(DateTime, server_default=func.now())
    last_seen = Column(DateTime, server_default=func.now())
    is_online = Column(Boolean, default=True)
    notes = Column(Text, nullable=True)

    scan_results = relationship("ScanResult", back_populates="device")


class Scan(Base):
    __tablename__ = "scans"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    scan_time = Column(DateTime, server_default=func.now())
    scan_type = Column(String(20), default="manual")
    network_range = Column(String(50))
    devices_found = Column(Integer, default=0)
    duration = Column(Integer, nullable=True)
    status = Column(String(20), default="running")

    results = relationship("ScanResult", back_populates="scan")


class ScanResult(Base):
    __tablename__ = "scan_results"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    scan_id = Column(Integer, ForeignKey("scans.id"))
    device_id = Column(Integer, ForeignKey("devices.id"), nullable=True)
    ip_address = Column(String(45))
    mac_address = Column(String(17), nullable=True)
    hostname = Column(String(255), nullable=True)
    vendor = Column(String(255), nullable=True)

    scan = relationship("Scan", back_populates="results")
    device = relationship("Device", back_populates="scan_results")
