"""Workflow executor for orchestrating GIS operations."""


class WorkflowExecutor:
    """Executes a sequence of GIS processing steps."""
    
    def __init__(self):
        """Initialize the workflow executor."""
        self.steps = []
        self.results = {}
    
    def add_step(self, step):
        """Add a step to the workflow."""
        self.steps.append(step)
    
    def execute(self, context):
        """Execute all workflow steps."""
        raise NotImplementedError
