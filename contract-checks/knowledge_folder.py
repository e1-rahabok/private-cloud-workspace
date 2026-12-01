"""The name of the folder that holds Agent E2's knowledge files in a clone, the one place the contract checks name it (DESIGN-37)."""
from __future__ import annotations

from pathlib import Path


def knowledge_folder(agent_e2: Path) -> str:
    """ai-knowledge, the folder's name since the rename of DESIGN-37."""
    return "ai-knowledge"
