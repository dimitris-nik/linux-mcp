#list and kill processes
import os
import signal
from typing import List, Dict, Any
from utils.run_command import run_command
import subprocess

def list_processes() -> List[Dict[str, Any]]:
    """List all running processes.
    
    Returns:
        A list of process names.
    """
    processes = []
    for pid in os.listdir('/proc'):
        if pid.isdigit():
            try:
                with open(os.path.join('/proc', pid, 'comm'), 'r') as f:
                    process_name = f.read().strip()
                    processes.append({'pid': int(pid), 'name': process_name})
            except IOError:
                continue
    return processes
def kill_process(pid: int) -> bool:
    """Kill a process by its PID.
    
    Args:
        pid: Process ID to kill.
    
    Returns:
        True if the process was killed successfully, False otherwise.
    """
    try:
        os.kill(pid, signal.SIGTERM)
        return True
    except ProcessLookupError:
        print(f"No such process with PID: {pid}")
        return False
    except PermissionError:
        print(f"Permission denied to kill process with PID: {pid}")
        return False

def list_applications() -> List[str]:
    """List installed applications (based on .desktop files).
    
    Returns:
        A list of application names.
    """
    command = "find /usr/share/applications/ ~/.local/share/applications/ -name \"*.desktop\" -printf \"%f\n\" | sort -u"
    output = run_command(command, capture_output=True, shell=True)
    app_names = output.splitlines()
    return app_names

def start_application(command: str) -> int:
    """Start a new application using gtk-launch.
    """
    command = f"gtk-launch {command}"
    process = subprocess.Popen(command, shell=True)
    return process.pid