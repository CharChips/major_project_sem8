"""Thresholding and classification operations."""


class Threshold:
    """Apply thresholds to raster data for classification."""
    
    def __init__(self, raster):
        """Initialize threshold operation.
        
        Args:
            raster: Input raster array or file.
        """
        self.raster = raster
    
    def apply_threshold(self, min_value, max_value):
        """Apply threshold to raster.
        
        Args:
            min_value: Minimum threshold value.
            max_value: Maximum threshold value.
        
        Returns:
            Binary or classified raster.
        """
        raise NotImplementedError
