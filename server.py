
from mcp.server.fastmcp import FastMCP
import json
import os
import uuid

mcp = FastMCP("Local Notes Server")

NOTES_FILE = os.path.join(os.path.dirname(__file__), "notes.json")


def load_notes():
    if not os.path.exists(NOTES_FILE):
        return []

    with open(NOTES_FILE, "r") as file:
        return json.load(file)


def save_notes(notes):
    with open(NOTES_FILE, "w") as file:
        json.dump(notes, file, indent=4)


@mcp.tool()
def create_note(title: str, content: str) -> str:
    """Create and save a new note."""
    notes = load_notes()

    note = {
        "id": str(uuid.uuid4())[:8],
        "title": title,
        "content": content
    }

    notes.append(note)
    save_notes(notes)

    return f"Note created successfully. ID: {note['id']}"


@mcp.tool()
def list_notes() -> list:
    """List all saved notes."""
    return load_notes()


@mcp.tool()
def search_notes(keyword: str) -> list:
    """Search notes by title or content."""
    notes = load_notes()

    return [
        note for note in notes
        if keyword.lower() in note["title"].lower()
        or keyword.lower() in note["content"].lower()
    ]


@mcp.tool()
def read_note(note_id: str) -> dict:
    """Read a note using its ID."""
    notes = load_notes()

    for note in notes:
        if note["id"] == note_id:
            return note

    return {"error": "Note not found"}


if __name__ == "__main__":
    mcp.run(transport="stdio")
