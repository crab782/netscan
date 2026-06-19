import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Badge } from '@/components/ui/badge';
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table';
import { useScanHistory } from '@/lib/hooks';

export function History() {
  const { scans, loading, error } = useScanHistory();

  const getStatusBadge = (status: string) => {
    switch (status) {
      case 'completed':
        return <Badge variant="success">完成</Badge>;
      case 'running':
        return <Badge variant="default">运行中</Badge>;
      case 'failed':
        return <Badge variant="destructive">失败</Badge>;
      default:
        return <Badge variant="secondary">{status}</Badge>;
    }
  };

  const getScanTypeBadge = (type: string) => {
    return type === 'manual' ? (
      <Badge variant="outline">手动</Badge>
    ) : (
      <Badge variant="secondary">定时</Badge>
    );
  };

  return (
    <div className="space-y-6">
      <h1 className="text-3xl font-bold">扫描历史</h1>

      <Card>
        <CardHeader>
          <CardTitle>扫描记录</CardTitle>
        </CardHeader>
        <CardContent>
          {loading ? (
            <div className="text-center py-8 text-muted-foreground">加载中...</div>
          ) : error ? (
            <div className="text-center py-8 text-destructive">{error}</div>
          ) : scans.length === 0 ? (
            <div className="text-center py-8 text-muted-foreground">暂无扫描记录</div>
          ) : (
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>ID</TableHead>
                  <TableHead>扫描时间</TableHead>
                  <TableHead>类型</TableHead>
                  <TableHead>网段</TableHead>
                  <TableHead>发现设备</TableHead>
                  <TableHead>耗时</TableHead>
                  <TableHead>状态</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {scans.map((scan) => (
                  <TableRow key={scan.id}>
                    <TableCell>{scan.id}</TableCell>
                    <TableCell>
                      {new Date(scan.scan_time).toLocaleString('zh-CN')}
                    </TableCell>
                    <TableCell>{getScanTypeBadge(scan.scan_type)}</TableCell>
                    <TableCell className="font-mono">
                      {scan.network_range || '-'}
                    </TableCell>
                    <TableCell>{scan.devices_found}</TableCell>
                    <TableCell>
                      {scan.duration ? `${scan.duration}s` : '-'}
                    </TableCell>
                    <TableCell>{getStatusBadge(scan.status)}</TableCell>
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
