"""OpenStreetMap (OSM) data loader."""


class OSMLoader:
    """Load and process OpenStreetMap data."""
    
    def __init__(self):
        """Initialize OSM loader."""
        self.data = None
    
    def load_from_bbox(self, bbox, tags):
        """Load OSM data from bounding box.
        
        Args:
            bbox: Bounding box (minx, miny, maxx, maxy).
            tags: OSM tags to filter features.
        
        Returns:
            GeoDataFrame with OSM features.
        """
        raise NotImplementedError
    
    def load_from_file(self, osm_file):
        """Load OSM data from file.
        
        Args:
            osm_file: Path to OSM file (.osm or .pbf).
        
        Returns:
            GeoDataFrame with OSM features.
        """
        raise NotImplementedError
