from abc import ABC, abstractmethod


class Driver(ABC):
    """Base class for every synchronization driver."""

    def __init__(self, device):
        self.device = device

    @abstractmethod
    def list(self, path):
        """List files in a path."""
        pass