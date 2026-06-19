import { useState, useEffect, useCallback } from 'react';
import { api } from '@/lib/api';
import type { Device, Scan, ScanDetail, ScanStatus, StatsOverview, StatsTrend } from '@/lib/types';

export function useDevices(onlineOnly = false) {
  const [devices, setDevices] = useState<Device[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchDevices = useCallback(async () => {
    try {
      setLoading(true);
      const data = await api.get<Device[]>(`/devices${onlineOnly ? '?online_only=true' : ''}`);
      setDevices(data);
      setError(null);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch devices');
    } finally {
      setLoading(false);
    }
  }, [onlineOnly]);

  useEffect(() => {
    fetchDevices();
  }, [fetchDevices]);

  return { devices, loading, error, refetch: fetchDevices };
}

export function useScanHistory(limit = 20) {
  const [scans, setScans] = useState<Scan[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchScans = useCallback(async () => {
    try {
      setLoading(true);
      const data = await api.get<Scan[]>(`/scan/history?limit=${limit}`);
      setScans(data);
      setError(null);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch scans');
    } finally {
      setLoading(false);
    }
  }, [limit]);

  useEffect(() => {
    fetchScans();
  }, [fetchScans]);

  return { scans, loading, error, refetch: fetchScans };
}

export function useScanDetail(scanId: number | null) {
  const [scan, setScan] = useState<ScanDetail | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (!scanId) {
      setScan(null);
      setLoading(false);
      return;
    }

    const fetchScan = async () => {
      try {
        setLoading(true);
        const data = await api.get<ScanDetail>(`/scan/${scanId}`);
        setScan(data);
        setError(null);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to fetch scan detail');
      } finally {
        setLoading(false);
      }
    };

    fetchScan();
  }, [scanId]);

  return { scan, loading, error };
}

export function useScanStatus() {
  const [status, setStatus] = useState<ScanStatus>({ is_scanning: false, current_scan_id: null, progress: null });
  const [loading, setLoading] = useState(true);

  const fetchStatus = useCallback(async () => {
    try {
      const data = await api.get<ScanStatus>('/scan/status');
      setStatus(data);
    } catch {
      // Ignore errors for status polling
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchStatus();
    const interval = setInterval(fetchStatus, 2000);
    return () => clearInterval(interval);
  }, [fetchStatus]);

  return { status, loading, refetch: fetchStatus };
}

export function useStatsOverview() {
  const [stats, setStats] = useState<StatsOverview | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const fetchStats = useCallback(async () => {
    try {
      setLoading(true);
      const data = await api.get<StatsOverview>('/stats/overview');
      setStats(data);
      setError(null);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch stats');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    fetchStats();
  }, [fetchStats]);

  return { stats, loading, error, refetch: fetchStats };
}

export function useStatsTrend(days = 7) {
  const [trend, setTrend] = useState<StatsTrend | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchTrend = async () => {
      try {
        setLoading(true);
        const data = await api.get<StatsTrend>(`/stats/trend?days=${days}`);
        setTrend(data);
        setError(null);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to fetch trend');
      } finally {
        setLoading(false);
      }
    };

    fetchTrend();
  }, [days]);

  return { trend, loading, error };
}

export function useStartScan() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const startScan = async (networkRange?: string) => {
    try {
      setLoading(true);
      setError(null);
      const data = await api.post<Scan>('/scan/start', networkRange ? { network_range: networkRange } : {});
      return data;
    } catch (err) {
      const message = err instanceof Error ? err.message : 'Failed to start scan';
      setError(message);
      throw new Error(message);
    } finally {
      setLoading(false);
    }
  };

  return { startScan, loading, error };
}
