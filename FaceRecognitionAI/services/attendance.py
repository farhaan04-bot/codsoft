import csv
from pathlib import Path

from config import ATTENDANCE_FILE


class AttendanceManager:
    def __init__(self, attendance_path=None):
        self.attendance_path = Path(attendance_path or ATTENDANCE_FILE)
        self.attendance_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.attendance_path.exists():
            self.attendance_path.write_text('name,status,timestamp\n', encoding='utf-8')

    def log(self, name, status='present'):
        with self.attendance_path.open('a', newline='', encoding='utf-8') as handle:
            writer = csv.writer(handle)
            writer.writerow([name, status])
        return {"name": name, "status": status}
