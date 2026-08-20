from __future__ import annotations
from pathlib import Path
from typing import List
from config import MESSAGES_DIR, KB_DIR, NOTES_DIR, DRAFTS_DIR, EXPORTS_DIR


class InquiryMemory:
    def read_message(self, message_id: str) -> str:
        path = MESSAGES_DIR / f"{message_id}.md"
        return path.read_text(encoding="utf-8") if path.exists() else ""

    def list_kb(self) -> List[str]:
        KB_DIR.mkdir(parents=True, exist_ok=True)
        return sorted(p.name for p in KB_DIR.glob("*.md"))

    def read_kb(self, name: str) -> str:
        path = KB_DIR / (name if name.endswith(".md") else f"{name}.md")
        return path.read_text(encoding="utf-8") if path.exists() else ""

    def write_note(self, name: str, content: str) -> Path:
        NOTES_DIR.mkdir(parents=True, exist_ok=True)
        path = NOTES_DIR / (name if name.endswith(".md") else f"{name}.md")
        path.write_text(content, encoding="utf-8")
        return path

    def read_note(self, name: str) -> str:
        path = NOTES_DIR / (name if name.endswith(".md") else f"{name}.md")
        return path.read_text(encoding="utf-8") if path.exists() else ""

    def write_draft(self, name: str, content: str) -> Path:
        DRAFTS_DIR.mkdir(parents=True, exist_ok=True)
        path = DRAFTS_DIR / (name if name.endswith(".md") else f"{name}.md")
        path.write_text(content, encoding="utf-8")
        return path

    def read_draft(self, name: str) -> str:
        path = DRAFTS_DIR / (name if name.endswith(".md") else f"{name}.md")
        return path.read_text(encoding="utf-8") if path.exists() else ""

    def write_export(self, name: str, content: str) -> Path:
        EXPORTS_DIR.mkdir(parents=True, exist_ok=True)
        path = EXPORTS_DIR / name
        path.write_text(content, encoding="utf-8")
        return path
