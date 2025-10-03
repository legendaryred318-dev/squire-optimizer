import schedule
import time
import threading
import json
from datetime import datetime, timedelta
from PyQt5.QtCore import QObject, pyqtSignal
from .backup_manager import BackupManager


class OptimizationScheduler(QObject):
    optimization_applied = pyqtSignal(str, object)  # profile_name, game_name or None

    def __init__(self):
        super().__init__()
        self.scheduled_tasks = {}
        self.is_running = False
        self.scheduler_thread = None
        self.backup_manager = BackupManager()

    def schedule_optimization(self, task_name, profile_name, game_name=None,
                              schedule_type='daily', time_str='18:00', days=None):
        task_id = f"{task_name}_{datetime.now().timestamp()}"
        task = {
            'id': task_id,
            'name': task_name,
            'profile': profile_name,
            'game': game_name,
            'schedule_type': schedule_type,
            'time': time_str,
            'days': days or [],
            'enabled': True,
            'last_run': None,
            'next_run': self._calculate_next_run(schedule_type, time_str, days or []),
        }
        self.scheduled_tasks[task_id] = task
        self._update_schedule()
        self.save_schedules()
        print(f"✅ Scheduled: {task_name} at {time_str} ({schedule_type})")
        return task_id

    def _calculate_next_run(self, schedule_type, time_str, days):
        now = datetime.now()
        if schedule_type == 'daily':
            try:
                hh, mm = map(int, time_str.split(':'))
                next_run = now.replace(hour=hh, minute=mm, second=0, microsecond=0)
                if next_run <= now:
                    next_run += timedelta(days=1)
                return next_run.isoformat()
            except Exception:
                return None
        if schedule_type == 'weekly' and days:
            try:
                names = ['mon','tue','wed','thu','fri','sat','sun']
                day_nums = [names.index(d.lower()) for d in days]
                cur = now.weekday()
                ahead = min(((d - cur) % 7) for d in day_nums)
                hh, mm = map(int, time_str.split(':'))
                next_run = now.replace(hour=hh, minute=mm, second=0, microsecond=0) + timedelta(days=ahead)
                return next_run.isoformat()
            except Exception:
                return None
        if schedule_type == 'startup':
            return None
        return None

    def _update_schedule(self):
        schedule.clear()
        for task_id, task in self.scheduled_tasks.items():
            if not task.get('enabled'):
                continue
            if task['schedule_type'] == 'daily':
                schedule.every().day.at(task['time']).do(self._execute_task, task_id)
            elif task['schedule_type'] == 'weekly':
                for day in task['days']:
                    getattr(schedule.every(), day.lower()).at(task['time']).do(self._execute_task, task_id)

    def _execute_task(self, task_id):
        task = self.scheduled_tasks.get(task_id)
        if not task or not task.get('enabled'):
            return
        try:
            print(f"🕒 Executing scheduled task: {task['name']}")
            self.optimization_applied.emit(task['profile'], task.get('game'))
            task['last_run'] = datetime.now().isoformat()
            task['next_run'] = self._calculate_next_run(task['schedule_type'], task['time'], task['days'])
            self.save_schedules()
        except Exception as e:
            print(f"❌ Scheduled task failed: {e}")

    def start_scheduler(self):
        if self.is_running:
            return
        self.is_running = True
        self.scheduler_thread = threading.Thread(target=self._scheduler_loop, daemon=True)
        self.scheduler_thread.start()
        print("✅ Optimization scheduler started")

    def stop_scheduler(self):
        self.is_running = False
        print("🛑 Optimization scheduler stopped")

    def _scheduler_loop(self):
        while self.is_running:
            try:
                schedule.run_pending()
                time.sleep(60)
            except Exception as e:
                print(f"❌ Scheduler error: {e}")
                time.sleep(300)

    def create_backup(self, backup_name="manual_backup"):
        return self.backup_manager.create_backup(backup_name)

    def restore_backup(self, backup_id):
        return self.backup_manager.restore_backup(backup_id)

    def get_scheduled_tasks(self):
        return self.scheduled_tasks

    def delete_task(self, task_id):
        if task_id in self.scheduled_tasks:
            del self.scheduled_tasks[task_id]
            self._update_schedule()
            self.save_schedules()
            return True
        return False

    def save_schedules(self):
        try:
            with open('schedules.json', 'w') as f:
                json.dump(self.scheduled_tasks, f, indent=2)
        except Exception as e:
            print(f"❌ Save schedules failed: {e}")

    def load_schedules(self):
        try:
            with open('schedules.json', 'r') as f:
                self.scheduled_tasks = json.load(f)
            self._update_schedule()
        except FileNotFoundError:
            self.scheduled_tasks = {}
        except Exception as e:
            print(f"❌ Load schedules failed: {e}")
