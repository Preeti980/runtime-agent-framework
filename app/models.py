from dataclasses import dataclass
from pathlib import Path
from uuid import UUID


@dataclass
class AgentContext:
    level: int
    max_level: int
    files_per_folder: int
    parent_path: Path
    parent_agent_id: UUID | None = None