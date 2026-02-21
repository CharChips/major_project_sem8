"""DEM (Digital Elevation Model) processing."""


class DEMProcessor:
    """Processor for Digital Elevation Model operations."""
    
    def __init__(self, dem_path):
        """Initialize DEM processor.
        
        Args:
            dem_path: Path to the DEM raster file.
        """
        self.dem_path = dem_path
    
    def load(self):
        """Load DEM data."""
        raise NotImplementedError
    
    def get_bounds(self):
        """Get DEM geographic bounds."""
        raise NotImplementedError
