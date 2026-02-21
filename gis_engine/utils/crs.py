"""Coordinate Reference System (CRS) management."""


class CRSManager:
    """Manage coordinate reference systems and transformations."""
    
    def __init__(self):
        """Initialize CRS manager."""
        self.source_crs = None
        self.target_crs = None
    
    def set_crs(self, crs):
        """Set a coordinate reference system.
        
        Args:
            crs: CRS string (EPSG code or WKT).
        """
        raise NotImplementedError
    
    def reproject(self, data, target_crs):
        """Reproject data to target CRS.
        
        Args:
            data: Spatial data (vector or raster).
            target_crs: Target CRS.
        
        Returns:
            Reprojected data.
        """
        raise NotImplementedError
    
    def get_crs_info(self, crs):
        """Get information about a CRS.
        
        Args:
            crs: CRS string or code.
        
        Returns:
            CRS metadata dictionary.
        """
        raise NotImplementedError
