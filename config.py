from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional

INBOX_ROOT = Path(__file__).resolve().parent / "examples" / "sample_inbox"
MESSAGES_DIR = INBOX_ROOT / "messages"
KB_DIR = INBOX_ROOT / "kb"
NOTES_DIR = INBOX_ROOT / "notes"
DRAFTS_DIR = INBOX_ROOT / "drafts"
EXPORTS_DIR = INBOX_ROOT / "exports"
CHECKLISTS_DIR = Path(__file__).resolve().parent / "checklists"

DEFAULT_MODEL = "claude-sonnet-4-20250514"
MAX_TOKENS = 4096
TEMPERATURE = 0.3


@dataclass
class AgentConfig:
    inbox_root: Path = field(default_factory=lambda: INBOX_ROOT)
    model: str = DEFAULT_MODEL
    max_tokens: int = MAX_TOKENS
    temperature: float = TEMPERATURE
    offline: bool = True
    api_key: Optional[str] = None

    def ensure_dirs(self) -> None:
        for d in (MESSAGES_DIR, KB_DIR, NOTES_DIR, DRAFTS_DIR, EXPORTS_DIR):
            d.mkdir(parents=True, exist_ok=True)
