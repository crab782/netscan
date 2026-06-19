import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Badge } from '@/components/ui/badge';
import { Wifi, WifiOff, RefreshCw, Monitor } from 'lucide-react';
import { useStatsOverview, useScanStatus, useStartScan } from '@/lib/hooks';

export function Dashboard() {
  const { stats, loading: statsLoading, refetch: refetchStats } = useStatsOverview();
  const { status } = useScanStatus();
  const { startScan, loading: scanLoading } = useStartScan();

  const handleScan = async () => {
    try {
      await startScan();
      setTimeout(() => refetchStats(), 3000);
    } catch (error) {
      console.error('Scan failed:', error);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-3xl font-bold">仪表盘</h1>
        <Button
          onClick={handleScan}
          disabled={status.is_scanning || scanLoading}
          className="gap-2"
        >
          {(status.is_scanning || scanLoading) ? (
            <>
              <RefreshCw className="h-4 w-4 animate-spin" />
              扫描中...
            </>
          ) : (
            <>
              <Wifi className="h-4 w-4" />
              开始扫描
            </>
          )}
        </Button>
      </div>

      {status.is_scanning && (
        <Card className="border-primary">
          <CardContent className="py-4">
            <div className="flex items-center gap-2">
              <RefreshCw className="h-4 w-4 animate-spin text-primary" />
              <span>正在扫描网络...</span>
            </div>
          </CardContent>
        </Card>
      )}

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">总设备数</CardTitle>
            <Monitor className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">
              {statsLoading ? '-' : stats?.total_devices ?? 0}
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">在线设备</CardTitle>
            <Wifi className="h-4 w-4 text-green-500" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-green-500">
              {statsLoading ? '-' : stats?.online_devices ?? 0}
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">离线设备</CardTitle>
            <WifiOff className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold text-muted-foreground">
              {statsLoading ? '-' : (stats ? stats.total_devices - stats.online_devices : 0)}
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">扫描次数</CardTitle>
            <RefreshCw className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">
              {statsLoading ? '-' : stats?.total_scans ?? 0}
            </div>
          </CardContent>
        </Card>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>最近扫描</CardTitle>
        </CardHeader>
        <CardContent>
          {stats?.last_scan_time ? (
            <div className="flex items-center gap-2">
              <span className="text-muted-foreground">上次扫描时间:</span>
              <span>{new Date(stats.last_scan_time).toLocaleString('zh-CN')}</span>
              <Badge variant="success">已完成</Badge>
            </div>
          ) : (
            <span className="text-muted-foreground">暂无扫描记录</span>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
