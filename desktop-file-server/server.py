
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


if __name__ == "__main__":
    mcp.run()
