import subprocess
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class FileChangeHandler(FileSystemEventHandler):
    def __init__(self, script_path):
        self.script_path = script_path
        self.process = None
        self.start_process()

    def start_process(self):
        if self.process:
            self.process.terminate()
            time.sleep(0.5)
        self.process = subprocess.Popen(['python3', self.script_path])

    def on_modified(self, event):
        if event.src_path.endswith('.py') or event.src_path.endswith('.yaml'):
            print(f"File changed: {event.src_path}, restarting...")
            self.start_process()

if __name__ == "__main__":
    script = "main_page.py"
    handler = FileChangeHandler(script)
    observer = Observer()
    observer.schedule(handler, ".", recursive=True)
    observer.start()

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()