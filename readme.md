# MCP Servers Using Antigravity CLI

A Python-based project demonstrating custom MCP server development using FastMCP and integration with Antigravity CLI.

## Project Overview

This project contains two MCP servers:

### 1. Notes Server

Manages notes stored in a local JSON file (`notes.json`).

**Tools:**
- `create_note` – Create a new note.
- `list_notes` – List all notes.
- `search_notes` – Search notes using keywords.
- `read_note` – Read a specific note.

### 2. Desktop File Manager

Allows AI applications to interact with files and folders on the macOS Desktop.

**Tools:**
- `list_files` – List files and folders.
- `list_folders` – List only folders.
- `create_file` – Create a new file.
- `create_folder` – Create a new folder.
- `read_file` – Read file contents.

## Project Structure

```text
agy-learning/
│
├── notes-server/
│   ├── server.py
│   └── notes.json
│
├── desktop-file-server/
│   └── server.py
│
└── venv/
```

## Technologies

- Python
- FastMCP
- Model Context Protocol (MCP)
- JSON
- pathlib
- Antigravity CLI

## Setup

**1. Clone the repository**

```bash
git clone <your-repository-url>
cd agy-learning
```

**2. Create and activate virtual environment**

```bash
python3 -m venv venv
source venv/bin/activate
```

**3. Install dependencies**

```bash
pip install mcp
```

## Antigravity Configuration

Open:

```text
~/.gemini/config/mcp_config.json
```

Add both MCP servers:

```json
{
  "mcpServers": {
    "notes-server": {
      "command": "/absolute/path/to/venv/bin/python",
      "args": [
        "/absolute/path/to/notes-server/server.py"
      ]
    },
    "desktop-file-manager": {
      "command": "/absolute/path/to/venv/bin/python",
      "args": [
        "/absolute/path/to/desktop-file-server/server.py"
      ]
    }
  }
}
```

Replace the paths with your actual project paths.

Restart Antigravity CLI and run:

```text
/mcp
```

Both servers and their tools should appear.

## Architecture

```text
         Antigravity CLI
             (Host)
               |
          MCP Client
               |
       +-------+-------+
       |               |
   Notes Server    File Manager
       |               |
   notes.json      macOS Desktop
```

## MCP Concepts Covered

- MCP Host, Client and Server
- MCP Tools and tool registration
- STDIO transport
- Multiple MCP server integration
- JSON data management
- Local filesystem operations

---

**Built to explore MCP server development and AI tool integration using Antigravity CLI.**