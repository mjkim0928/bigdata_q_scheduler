import requests
import time
import re
import threading
from config import RM_HOST

class JobProfiler:
    def __init__(self):
        self.metrics = {'cpu':[], 'memory': [], "elapsed": 0.0}
        self.running = False
        self.app_id = None

    def _get_app_id_from_logs(self, process):
        while True:
            line = process.stderr.readline()
            if not line: break
            line = line.strip()
            match = re.search(r'(application_\d+_\d+)', line)
            if match:
                self.app_id = match.group(1)
                print(f"Detected App ID: {self.app_id}")
                break

    def monitor(self, process):

        self._get_app_id_from_logs(process)
        
        if not self.app_id:
            print("Failed to detect Application ID.")
            return

        self.running = True
        while process.poll() is None:
            try:
                url = f"{RM_HOST}/ws/v1/cluster/apps/{self.app_id}"
                resp = requests.get(url)
                if resp.status_code == 200:
                    data = resp.json()
                    app = data.get('app', {})
                    elapsed = app.get("elapsedTime", 1e-6) // 1000
                    if elapsed == 0:
                        elapsed = 1e-6
                    self.metrics["elapsed"] = elapsed
                    mem = app.get('memorySeconds', 0) / elapsed
                    cpu = app.get('vcoreSeconds', 0) / elapsed
                    self.metrics['memory'].append(mem)
                    self.metrics['cpu'].append(cpu)
            except Exception as e:
                print(f"Monitoring Error: {e}")
            time.sleep(1)
        self.running = False

    def get_profile(self):
        return self.metrics