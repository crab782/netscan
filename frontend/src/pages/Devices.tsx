import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Badge } from '@/components/ui/badge';
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table';
import { Wifi, RefreshCw, WifiOff } from 'lucide-react';
import { useDevices, useScanStatus, useStartScan } from '@/lib/hooks';

export function Devices() {
  const { devices, loading, error, refetch } = useDevices();
  const { status } = useScanStatus();
  const { startScan, loading: scanLoading } = useStartScan();

  const handleScan = async () => {
    try {
      await startScan();
      setTimeout(() => refetch(), 3000);
    } catch (error) {
      console.error('Scan failed:', error);
    }
  };

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-3xl font-bold">设备列表</h1>
        <div className="flex gap-2">
          <Button variant="outline" onClick={() => refetch()} className="gap-2">
            <RefreshCw className="h-4 w-4" />
            刷新
          </Button>
          <Button
            onClick={handleScan}
            disabled={status.is_scanning || scanLoading}
            className="gap-2"
          >
            <Wifi className="h-4 w-4" />
            扫描
          </Button>
        </div>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>已发现设备 ({devices.length})</CardTitle>
        </CardHeader>
        <CardContent>
          {loading ? (
            <div className="text-center py-8 text-muted-foreground">加载中...</div>
          ) : error ? (
            <div className="text-center py-8 text-destructive">{error}</div>
          ) : devices.length === 0 ? (
            <div className="text-center py-8 text-muted-foreground">
              暂无设备，点击"扫描"开始扫描网络
            </div>
          ) : (
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>状态</TableHead>
                  <TableHead>IP 地址</TableHead>
                  <TableHead>MAC 地址</TableHead>
                  <TableHead>主机名</TableHead>
                  <TableHead>厂商</TableHead>
                  <TableHead>最后在线</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {devices.map((device) => (
                  <TableRow key={device.id}>
                    <TableCell>
                      {device.is_online ? (
                        <Badge variant="success" className="gap-1">
                          <Wifi className="h-3 w-3" />
                          在线
                        </Badge>
                      ) : (
                        <Badge variant="secondary" className="gap-1">
                          <WifiOff className="h-3 w-3" />
                          离线
                        </Badge>
                      )}
                    </TableCell>
                    <TableCell className="font-mono">{device.ip_address}</TableCell>
                    <TableCell className="font-mono">
                      {device.mac_address || '-'}
                    </TableCell>
                    <TableCell>{device.hostname || '-'}</TableCell>
                    <TableCell>{device.vendor || '-'}</TableCell>
                    <TableCell>
                      {new Date(device.last_seen).toLocaleString('zh-CN')}
                    </TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
