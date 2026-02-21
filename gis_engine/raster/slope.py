"""Slope calculation from Digital Elevation Models."""


class SlopeCalculator:
    """Calculate slope from DEM data."""
    
    def __init__(self, dem_processor):
        """Initialize slope calculator.
        
        Args:
            dem_processor: DEMProcessor instance.
        """
        self.dem = dem_processor
    
    def calculate(self, method='horn'):
        """Calculate slope.
        
        Args:
            method: Slope calculation method ('horn', 'zevenbergen-thorne').
        
        Returns:
            Slope raster array.
        """
        raise NotImplementedError
