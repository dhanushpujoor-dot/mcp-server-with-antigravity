
from pathlib import Path
from mcp.server.fastmcp import FastMCP

# Initialize MCP server
mcp = FastMCP("desktop-file-manager")

# Restrict access to Desktop
DESKTOP_PATH = (Path.home() / "Desktop").resolve()


def get_safe_path(path: str = "") -> Path:
    """Ensure paths stay inside Desktop."""
    target = (DESKTOP_PATH / path).resolve()

    if not target.is_relative_to(DESKTOP_PATH):
        raise ValueError("Access outside Desktop is not allowed")

    return target


@mcp.tool()
def list_files(path: str = "") -> list:
    """List files and folders inside a Desktop directory."""
    target = get_safe_path(path)

    if not target.is_dir():
        raise ValueError("Directory does not exist")

    return [
        {
            "name": item.name,
            "type": "folder" if item.is_dir() else "file"
        }
        for item in target.iterdir()
    ]


@mcp.tool()
def list_folders(path: str = "") -> list:
    """List only folders inside a Desktop directory."""
    target = get_safe_path(path)

    if not target.is_dir():
        raise ValueError("Directory does not exist")

    return [
        item.name
        for item in target.iterdir()
        if item.is_dir()
    ]


@mcp.tool()
def create_file(path: str, content: str = "") -> str:
    """Create a file inside Desktop with optional content."""
    target = get_safe_path(path)

    if target.exists():
        raise ValueError("File or folder already exists")

    if not target.parent.is_dir():
        raise ValueError("Parent directory does not exist")

    target.write_text(content, encoding="utf-8")

    return f"File created successfully: {target.name}"


@mcp.tool()
def create_folder(path: str) -> str:
    """Create a folder inside Desktop."""
    target = get_safe_path(path)

    if target.exists():
        raise ValueError("File or folder already exists")

    if not target.parent.is_dir():
        raise ValueError("Parent directory does not exist")

    target.mkdir()

    return f"Folder created successfully: {target.name}"


@mcp.tool()
def read_file(path: str) -> str:
    """Read the contents of a text file inside Desktop."""
    target = get_safe_path(path)

    if not target.exists():
        raise ValueError("File does not exist")

    if not target.is_file():
        raise ValueError("The specified path is not a file")

    if target.is_symlink():
        raise ValueError("Symbolic links are not allowed")

    if target.stat().st_size > 1_000_000:
        raise ValueError("File is too large to read (maximum 1 MB)")

    return target.read_text(encoding="utf-8")


if __name__ == "__main__":
    mcp.run()
