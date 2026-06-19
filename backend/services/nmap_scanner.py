import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import List, Dict, Optional
import asyncio
from datetime import datetime

from backend.config import find_nmap, get_local_network, settings


class NmapScanner:
    def __init__(self):
        self.nmap_path: Optional[Path] = None
        self._scan_process: Optional[subprocess.Popen] = None
        self._is_scanning = False
    
    def init_nmap(self) -> Path:
        self.nmap_path = find_nmap()
        return self.nmap_path
    
    def scan_network(self, network_range: Optional[str] = None) -> List[Dict]:
        if not self.nmap_path:
            self.init_nmap()
        
        if not network_range:
            network_range = settings.network_range or get_local_network()
        
        cmd = [
            str(self.nmap_path),
            "-sn",
            network_range,
            "-oX",
            "-"
        ]
        
        self._is_scanning = True
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=300
            )
            
            if result.returncode != 0:
                raise RuntimeError(f"nmap scan failed: {result.stderr}")
            
            devices = self.parse_xml(result.stdout)
            return devices
        finally:
            self._is_scanning = False
    
    async def scan_network_async(self, network_range: Optional[str] = None) -> List[Dict]:
        if not self.nmap_path:
            self.init_nmap()
        
        if not network_range:
            network_range = settings.network_range or get_local_network()
        
        cmd = [
            str(self.nmap_path),
            "-sn",
            network_range,
            "-oX",
            "-"
        ]
        
        self._is_scanning = True
        try:
            process = await asyncio.create_subprocess_exec(
                *cmd,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            
            stdout, stderr = await process.communicate()
            
            if process.returncode != 0:
                raise RuntimeError(f"nmap scan failed: {stderr.decode()}")
            
            devices = self.parse_xml(stdout.decode())
            return devices
        finally:
            self._is_scanning = False
    
    def parse_xml(self, xml_output: str) -> List[Dict]:
        if not xml_output.strip():
            return []
        
        try:
            root = ET.fromstring(xml_output)
        except ET.ParseError:
            return []
        
        devices = []
        
        for host in root.findall("host"):
            status = host.find("status")
            if status is None or status.get("state") != "up":
                continue
            
            device = {
                "ip": None,
                "mac": None,
                "hostname": None,
                "vendor": None
            }
            
            for addr in host.findall("address"):
                addr_type = addr.get("addrtype")
                if addr_type == "ipv4":
                    device["ip"] = addr.get("addr")
                elif addr_type == "ipv6":
                    if device["ip"] is None:
                        device["ip"] = addr.get("addr")
                elif addr_type == "mac":
                    device["mac"] = addr.get("addr")
                    device["vendor"] = addr.get("vendor", "")
            
            hostnames = host.find("hostnames")
            if hostnames is not None:
                hostname = hostnames.find("hostname")
                if hostname is not None:
                    device["hostname"] = hostname.get("name")
            
            if device["ip"]:
                devices.append(device)
        
        return devices
    
    @property
    def is_scanning(self) -> bool:
        return self._is_scanning


scanner = NmapScanner()
