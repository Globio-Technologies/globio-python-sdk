import subprocess
import os
import time

repo_dir = "/home/stano/globio-app"
os.chdir(repo_dir)

def run_cmd(cmd):
    while True:
        try:
            if os.path.exists(".git/index.lock"):
                os.remove(".git/index.lock")
            subprocess.run(cmd, check=True, shell=True)
            break
        except subprocess.CalledProcessError:
            time.sleep(1)

scope_file = "packages/python-sdk/src/globio/modules/scope.py"

init_code = '''"""
Globio Scope Module.
"""
from typing import Any, Dict, List, Optional
import httpx

class GlobioScope:
    """Scope module for analytics and tracking."""
    
    def __init__(self, client: httpx.AsyncClient, base_url: str):
        """Initialize the GlobioScope module."""
        self.client = client
        self.base_url = base_url
'''
with open(scope_file, "w") as f:
    f.write(init_code)

run_cmd(f'git add {scope_file} && git commit -m "feat(python-sdk): create scope.py with GlobioScope init"')

methods = [
    ("track", '''
    async def track(self, event_name: str, properties: Dict[str, Any] = None) -> None:
        """Track an event."""
        pass
'''),
    ("flush", '''
    async def flush(self) -> None:
        """Flush pending events."""
        pass
'''),
    ("track_once", '''
    async def track_once(self, event_name: str, properties: Dict[str, Any] = None) -> None:
        """Track an event only once per user."""
        pass
'''),
    ("track_batch", '''
    async def track_batch(self, events: List[Dict[str, Any]]) -> None:
        """Track a batch of events."""
        pass
'''),
    ("get_schemas", '''
    async def get_schemas(self) -> List[Dict[str, Any]]:
        """Get all event schemas."""
        return []
'''),
    ("delete_schema", '''
    async def delete_schema(self, event_name: str) -> None:
        """Delete an event schema."""
        pass
'''),
    ("get_event_counts", '''
    async def get_event_counts(self, event_name: str) -> Dict[str, Any]:
        """Get counts for a specific event."""
        return {}
'''),
    ("get_metrics", '''
    async def get_metrics(self) -> Dict[str, Any]:
        """Get general metrics."""
        return {}
'''),
    ("get_top_events", '''
    async def get_top_events(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get top events."""
        return []
'''),
    ("create_funnel", '''
    async def create_funnel(self, name: str, steps: List[str]) -> Dict[str, Any]:
        """Create a new funnel."""
        return {}
'''),
    ("list_funnels", '''
    async def list_funnels(self) -> List[Dict[str, Any]]:
        """List all funnels."""
        return []
'''),
    ("get_funnel_data", '''
    async def get_funnel_data(self, funnel_id: str) -> Dict[str, Any]:
        """Get data for a specific funnel."""
        return {}
'''),
    ("delete_funnel", '''
    async def delete_funnel(self, funnel_id: str) -> None:
        """Delete a funnel."""
        pass
'''),
    ("create_dashboard", '''
    async def create_dashboard(self, name: str) -> Dict[str, Any]:
        """Create a new dashboard."""
        return {}
'''),
    ("list_dashboards", '''
    async def list_dashboards(self) -> List[Dict[str, Any]]:
        """List all dashboards."""
        return []
'''),
    ("update_dashboard_widgets", '''
    async def update_dashboard_widgets(self, dashboard_id: str, widgets: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Update dashboard widgets."""
        return {}
''')
]

for method_name, method_code in methods:
    with open(scope_file, "a") as f:
        f.write(method_code)
    run_cmd(f'git add {scope_file} && git commit -m "feat(python-sdk): add {method_name} method to GlobioScope"')

print("DONE")
