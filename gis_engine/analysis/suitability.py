"""Suitability analysis for multi-criteria evaluation."""


class SuitabilityAnalysis:
    """Perform multi-criteria suitability analysis."""
    
    def __init__(self):
        """Initialize suitability analyzer."""
        self.criteria = []
        self.weights = []
    
    def add_criterion(self, raster, weight):
        """Add a suitability criterion.
        
        Args:
            raster: Criterion raster layer.
            weight: Weight for this criterion (0-1).
        """
        self.criteria.append(raster)
        self.weights.append(weight)
    
    def calculate(self):
        """Calculate suitability index using weighted sum.
        
        Returns:
            Suitability raster (0-100 or normalized).
        """
        raise NotImplementedError
