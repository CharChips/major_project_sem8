"""Registry for tracking available GIS processing steps."""


class StepRegistry:
    """Manages registration and lookup of available processing steps."""
    
    def __init__(self):
        """Initialize the step registry."""
        self.steps = {}
    
    def register(self, name, step_class):
        """Register a new processing step."""
        self.steps[name] = step_class
    
    def get(self, name):
        """Retrieve a registered processing step."""
        return self.steps.get(name)
    
    def list_steps(self):
        """List all available steps."""
        return list(self.steps.keys())
