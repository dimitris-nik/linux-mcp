from typing import Any
import httpx
import logging
from mcp.server.fastmcp import FastMCP
import capabilities.files
import capabilities.processes
# Initialize FastMCP server

mcp = FastMCP("linux-mcp")
logging.basicConfig(filename='linux-mcp.log', 
                    format='%(asctime)s - %(levelname)s - %(message)s', level=logging.INFO, filemode='w')



@mcp.tool()
def list_directory_files(directory: str, sortby: str = None) -> Any:
    """List files in a directory with optional sorting.
    
    Args:
        directory: Path to the directory to list files from
        sortby: Sort method - 'alphabetical', 'chronological', 'size', or None (default)
    
    Returns:
        List of file names in the directory
    """
    return capabilities.files.list_files(directory, sortby=sortby)

@mcp.tool()
def read_file_content(file_path: str) -> str:
    """Read the content of a file.
    
    Args:
        file_path: Path to the file to read
    
    Returns:
        Content of the file as a string
    """
    return capabilities.files.read_file(file_path)

@mcp.tool()
def list_processes() -> Any:
    """List all running processes.
    
    Returns:
        A list of process names.
    """
    return capabilities.processes.list_processes()

@mcp.tool()
def kill_process(pid: int) -> bool:
    """Kill a process by its PID.
    
    Args:
        pid: Process ID to kill.
    
    Returns:
        True if the process was killed successfully, False otherwise.
    """
    return capabilities.processes.kill_process(pid)

@mcp.tool()
def list_installed_applications() -> Any:
    """List installed applications (.desktop file names).
    
    Returns:
        A list of installed application names.
    """
    return capabilities.processes.list_applications()

@mcp.tool()
def launch_application(command: str) -> int:
    """Launch an application based on .desktop file.
    
    Args:
        command: .desktop file name or application command.
    
    Returns:
        The PID of the launched application.
    """
    return capabilities.processes.start_application(command)

def main():
    # Initialize and run the server
    mcp.run(transport='stdio')

if __name__ == "__main__":
    main()

