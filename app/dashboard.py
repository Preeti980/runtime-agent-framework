from app.statistics import stats


class RuntimeDashboard:

    @staticmethod
    def print_dashboard():

        print("\n")
        print("=" * 70)
        print("                RUNTIME DASHBOARD")
        print("=" * 70)

        print(f"Runtime Agents    : {stats.total_agents}")
        print(f"Folders Created   : {stats.folders_created}")
        print(f"Files Created     : {stats.files_created}")
        print(f"Maximum Depth     : {stats.max_depth}")

        print("=" * 70)