export interface Device {
  id: number;
  ip_address: string;
  mac_address: string | null;
  hostname: string | null;
  vendor: string | null;
  first_seen: string;
  last_seen: string;
  is_online: boolean;
  notes: string | null;
}

export interface Scan {
  id: number;
  scan_time: string;
  scan_type: string;
  network_range: string | null;
  devices_found: number;
  duration: number | null;
  status: string;
}

export interface ScanResult {
  id: number;
  scan_id: number;
  device_id: number | null;
  ip_address: string;
  mac_address: string | null;
  hostname: string | null;
  vendor: string | null;
}

export interface ScanDetail extends Scan {
  results: ScanResult[];
}

export interface ScanStatus {
  is_scanning: boolean;
  current_scan_id: number | null;
  progress: string | null;
}

export interface StatsOverview {
  total_devices: number;
  online_devices: number;
  total_scans: number;
  last_scan_time: string | null;
}

export interface DeviceTrendItem {
  date: string;
  count: number;
}

export interface StatsTrend {
  data: DeviceTrendItem[];
}
