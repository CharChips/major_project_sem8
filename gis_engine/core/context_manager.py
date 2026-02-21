"""Context manager for maintaining workflow state and data."""


class ContextManager:
    """Manages workflow context and intermediate data."""
    
    def __init__(self):
        """Initialize the context manager."""
        self.data = {}
    
    def set(self, key, value):
        """Store a value in context."""
        self.data[key] = value
    
    def get(self, key):
        """Retrieve a value from context."""
        return self.data.get(key)
    
    def clear(self):
        """Clear all context data."""
        self.data.clear()
