"""GIS Engine - Main application entry point."""

from core import WorkflowExecutor, StepRegistry, ContextManager
from utils import Logger


def main():
    """Main entry point for GIS Engine."""
    logger = Logger('gis_engine.main')
    logger.setup()
    
    logger.info('Initializing GIS Engine')
    
    # Initialize core components
    executor = WorkflowExecutor()
    registry = StepRegistry()
    context = ContextManager()
    
    logger.info('GIS Engine initialized successfully')


if __name__ == '__main__':
    main()
