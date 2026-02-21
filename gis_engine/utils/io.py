"""File I/O operations for various GIS formats."""


class FileIO:
    """Handle reading and writing of GIS data formats."""
    
    @staticmethod
    def read_vector(filepath):
        """Read vector data from file.
        
        Args:
            filepath: Path to vector file (shapefile, geojson, etc).
        
        Returns:
            GeoDataFrame.
        """
        raise NotImplementedError
    
    @staticmethod
    def write_vector(geodataframe, filepath):
        """Write vector data to file.
        
        Args:
            geodataframe: GeoDataFrame to write.
            filepath: Output file path.
        """
        raise NotImplementedError
    
    @staticmethod
    def read_raster(filepath):
        """Read raster data from file.
        
        Args:
            filepath: Path to raster file (tif, tiff, etc).
        
        Returns:
            Raster data and metadata.
        """
        raise NotImplementedError
    
    @staticmethod
    def write_raster(raster, filepath):
        """Write raster data to file.
        
        Args:
            raster: Raster array to write.
            filepath: Output file path.
        """
        raise NotImplementedError
