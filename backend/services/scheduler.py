from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger
from typing import Callable, Optional
from datetime import datetime

from backend.config import settings


class ScanScheduler:
    def __init__(self):
        self.scheduler = BackgroundScheduler()
        self._job_id = "scheduled_scan"
        self._scan_callback: Optional[Callable] = None
    
    def set_scan_callback(self, callback: Callable):
        self._scan_callback = callback
    
    def start(self):
        if not self.scheduler.running:
            self.scheduler.start()
        
        if settings.scheduler_enabled and self._scan_callback:
            self.add_scheduled_job()
    
    def stop(self):
        if self.scheduler.running:
            self.scheduler.shutdown()
    
    def add_scheduled_job(self):
        if not self._scan_callback:
            return
        
        if self.scheduler.get_job(self._job_id):
            self.scheduler.remove_job(self._job_id)
        
        trigger = CronTrigger.from_crontab(settings.scheduler_cron)
        self.scheduler.add_job(
            self._scan_callback,
            trigger=trigger,
            id=self._job_id,
            replace_existing=True
        )
    
    def remove_scheduled_job(self):
        if self.scheduler.get_job(self._job_id):
            self.scheduler.remove_job(self._job_id)
    
    def update_schedule(self, cron_expression: str):
        from backend.config import settings
        
        class TempSettings:
            scheduler_cron = cron_expression
        
        old_cron = settings.scheduler_cron
        settings.scheduler_cron = cron_expression
        
        try:
            self.remove_scheduled_job()
            if settings.scheduler_enabled and self._scan_callback:
                self.add_scheduled_job()
        except Exception:
            settings.scheduler_cron = old_cron
            raise
    
    def get_next_run_time(self) -> Optional[datetime]:
        job = self.scheduler.get_job(self._job_id)
        if job:
            return job.next_run_time
        return None
    
    @property
    def is_scheduled(self) -> bool:
        return self.scheduler.get_job(self._job_id) is not None


scan_scheduler = ScanScheduler()
