# Standard Library
import logging
from dataclasses import dataclass, field
from datetime import datetime
from queue import Queue


@dataclass(order=True, frozen=True)
class Event[T]:
    timestamp: datetime = field(default_factory=datetime.now)
    log_level: int = logging.INFO
    source: str = ""
    data: T | None = None


class Trace[T](Queue[Event[T]]):
    pass


def merge[T](trace1: Trace[T], trace2: Trace[T]) -> Trace[T]:
    return Trace[T]()
