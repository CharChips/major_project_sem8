"""Raster reclassification operations."""


class Reclassify:
    """Reclassify raster values into new categories."""
    
    def __init__(self, raster):
        """Initialize reclassifier.
        
        Args:
            raster: Input raster array or file.
        """
        self.raster = raster
    
    def apply_rules(self, classification_rules):
        """Apply reclassification rules.
        
        Args:
            classification_rules: Dictionary mapping input to output values.
        
        Returns:
            Reclassified raster.
        """
        raise NotImplementedError
