"""Spatial overlay operations."""


class Overlay:
    """Perform spatial overlays between layers."""
    
    def __init__(self, layer1, layer2):
        """Initialize overlay operation.
        
        Args:
            layer1: First GeoDataFrame.
            layer2: Second GeoDataFrame.
        """
        self.layer1 = layer1
        self.layer2 = layer2
    
    def intersection(self):
        """Compute spatial intersection."""
        raise NotImplementedError
    
    def union(self):
        """Compute spatial union."""
        raise NotImplementedError
    
    def difference(self):
        """Compute spatial difference."""
        raise NotImplementedError
