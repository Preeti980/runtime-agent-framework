from dataclasses import dataclass
from datetime import datetime


@dataclass
class RuntimeStatistics:
    total_agents: int = 0
    folders_created: int = 0
    files_created: int = 0
    max_depth: int = 0
    started_at: datetime | None = None
    finished_at: datetime | None = None


stats = RuntimeStatistics()