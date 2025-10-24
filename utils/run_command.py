import subprocess
from typing import List, Optional, Union

def run_command(
    command: Union[str, List[str]],
    capture_output: bool = True,
    shell: bool = True,
    cwd: Optional[str] = None,
    check: bool = False
) -> str:
    """
    Run a shell command and optionally capture its output quietly.

    Args:
        command: The command to execute (string or list of args).
        capture_output: If True, captures and returns stdout (no console output).
        shell: If True, runs the command through the shell (needed for pipes/redirection).
        cwd: Optional working directory for command execution.
        check: If True, raises CalledProcessError if command fails.

    Returns:
        The stdout output as a string (if capture_output=True), otherwise an empty string.
    """
    if capture_output:
        result = subprocess.run(
            command,
            shell=shell,
            cwd=cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=check
        )
        return result.stdout.strip()
    else:
        subprocess.run(command, shell=shell, cwd=cwd, check=check)
        return ""
    