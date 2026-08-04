from datetime import datetime

from app.agent import FolderAgent
from app.models import AgentContext
from app.config import BASE_OUTPUT
from app.statistics import stats
from app.dashboard import RuntimeDashboard


class AgentOrchestrator:

    def __init__(self, levels, files):

        self.levels = levels
        self.files = files

    def start(self):

        stats.started_at = datetime.now()

        context = AgentContext(
            level=1,
            max_level=self.levels,
            files_per_folder=self.files,
            parent_path=BASE_OUTPUT,
            parent_agent_id=None
        )

        root = FolderAgent(context)

        root.run()

        stats.finished_at = datetime.now()

        RuntimeDashboard.print_dashboard()

        duration = (
            stats.finished_at -
            stats.started_at
        ).total_seconds()

        print(f"\nTotal Execution Time : {duration:.3f} sec")