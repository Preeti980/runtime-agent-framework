import time
import uuid
from datetime import datetime

from app.models import AgentContext
from app.lifecycle import AgentState
from app.filesystem import create_folder, create_files
from app.logger import logger
from app.statistics import stats

class FolderAgent:

    def __init__(self, context: AgentContext):

        self.context = context

        self.agent_id = uuid.uuid4()

        self.state = AgentState.CREATED

        self.created_at = datetime.now()

        self.started_at = None

        self.finished_at = None

        # Update runtime statistics
        stats.total_agents += 1

        if context.level > stats.max_depth:
            stats.max_depth = context.level

    def change_state(self, state):

        self.state = state

        logger.info(f"STATE -> {state.value}")

    def print_header(self):

        logger.info("")
        logger.info("=" * 70)
        logger.info("                RUNTIME AGENT")
        logger.info("=" * 70)

        logger.info(f"Agent ID        : {self.agent_id}")
        logger.info(f"Parent Agent ID : {self.context.parent_agent_id}")
        logger.info(f"Level           : {self.context.level}")
        logger.info(f"Owns Folder     : Folder{self.context.level}")
        logger.info(f"Created At      : {self.created_at}")
        logger.info("")

    def think(self):

        logger.info("AGENT REASONING")
        logger.info("-" * 70)

        logger.info(f"I own Folder{self.context.level}")

        if self.context.level < self.context.max_level:

            logger.info("Decision:")

            logger.info("✓ Create my folder")

            logger.info("✓ Create files")

            logger.info("✓ Spawn next runtime agent")

            logger.info("✓ Wait for child")

            logger.info("✓ Terminate")

        else:

            logger.info("Decision:")

            logger.info("✓ Create folder")

            logger.info("✓ Create files")

            logger.info("✓ Terminate")

        logger.info("-" * 70)

    def run(self):

        self.started_at = datetime.now()

        self.print_header()

        self.change_state(AgentState.INITIALIZED)

        self.change_state(AgentState.PLANNING)

        self.think()

        self.change_state(AgentState.RUNNING)

        folder = self.context.parent_path / f"Folder{self.context.level}"

        self.change_state(AgentState.CREATING_FOLDER)

        create_folder(folder)
        stats.folders_created += 1

        self.change_state(AgentState.CREATING_FILES)

        create_files(folder, self.context.files_per_folder)
        stats.files_created += self.context.files_per_folder
        logger.info("Folder Created Successfully")

        logger.info("Files Created Successfully")

        if self.context.level < self.context.max_level:

            self.change_state(AgentState.SPAWNING_CHILD)

            logger.info("Creating Child Runtime Agent...")

            child_context = AgentContext(

                level=self.context.level + 1,

                max_level=self.context.max_level,

                files_per_folder=self.context.files_per_folder,

                parent_path=folder,

                parent_agent_id=self.agent_id

            )

            child = FolderAgent(child_context)

            self.change_state(AgentState.WAITING)

            child.run()

        self.change_state(AgentState.COMPLETED)

        self.finished_at = datetime.now()

        duration = (self.finished_at - self.started_at).total_seconds()

        logger.info("")
        logger.info("Execution Summary")
        logger.info("-" * 70)
        logger.info(f"Agent ID : {self.agent_id}")
        logger.info(f"Execution Time : {duration:.3f} sec")
        logger.info(f"State : COMPLETED")
        logger.info("-" * 70)

        self.change_state(AgentState.TERMINATED)