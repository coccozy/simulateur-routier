"""Package Python de simulation de trafic routier."""

from .models import Road, RoadNetwork, Vehicle
from .simulator import SimulationResult, TrafficSimulation

__all__ = [
    "Road",
    "RoadNetwork",
    "Vehicle",
    "TrafficSimulation",
    "SimulationResult",
    "__version__",
]

__version__ = "1.0.0"
