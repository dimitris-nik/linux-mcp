import os
from pathlib import Path
from utils.run_command import run_command

def list_files(directory, sortby=None):
    # Validate directory
    dir_path = Path(directory)
    if not dir_path.exists():
        raise FileNotFoundError(f"Directory not found: {directory}")
    if not dir_path.is_dir():
        raise NotADirectoryError(f"Path is not a directory: {directory}")
    
    # Get all files and directories
    items = [f.name for f in dir_path.iterdir() if f.is_file() or f.is_dir()]
    
    # Sort based on sortby parameter
    if sortby is None:
        return items
    elif sortby == 'alphabetical':
        return sorted(items)
    elif sortby == 'chronological':
        # Doesnt work for directories yet
        items_with_time = [(f, (dir_path / f).stat().st_mtime) for f in items]
        sorted_items = sorted(items_with_time, key=lambda x: x[1], reverse=True)
        return [f[0] for f in sorted_items]
    elif sortby == 'size':
        items_with_size = [(f, (dir_path / f).stat().st_size) for f in items]
        sorted_items = sorted(items_with_size, key=lambda x: x[1], reverse=True)
        return [f[0] for f in sorted_items]
    else:
        raise ValueError(f"Invalid sortby value: {sortby}. Use 'alphabetical', 'chronological', 'size', or None")

def read_file(file_path):
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    if not path.is_file():
        raise IsADirectoryError(f"Path is not a file: {file_path}")
    
    with path.open('r') as f:
        content = f.read()
    return content


