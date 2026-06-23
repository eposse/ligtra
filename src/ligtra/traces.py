# Standard Library
from dataclasses import dataclass, field
from datetime import datetime
from pprint import pformat
from textwrap import indent
from typing import Iterable, Iterator


@dataclass(order=True, frozen=True)
class Tag:
    label: str = ""


@dataclass(order=True, frozen=True)
class Event[T]:
    timestamp: datetime = field(default_factory=datetime.now)
    tag: Tag = Tag()
    source: str = ""
    data: T | None = None

    def __str__(self) -> str:
        return f"ev({self.timestamp.toordinal()}, '{self.tag.label}')"


class Trace[T](Iterable[Event[T]]):

    def __init__(self, events: list[Event[T]] | None = None) -> None:
        self.__list = list[Event[T]]()
        if events is not None:
            for event in events:
                self.put(event)

    def __iter__(self) -> Iterator[Event[T]]:
        return iter(self.__list)

    def put(self, event: Event[T]) -> "Trace[T]":
        self.__list.append(event)
        return self

    def get(self) -> Event[T] | None:
        try:
            return self.__list.pop(0)
        except IndexError:
            return None
    
    def __repr__(self) -> str:
        return f"Trace(\n{indent(pformat(self.__list), "   ")})"

    def __str__(self) -> str:
        raw_str_items = [str(item) for item in self.__list]
        return f"Trace([{", ".join(raw_str_items)}])"


def bin_older[T](event1: Event[T] | None, event2: Event[T] | None) -> tuple[int,Event[T]] | None:
    if event1 is None:
        if event2 is None:
            return None
        return (1, event2)
    if event2 is None:
        return (0, event1)
    if event1 <= event2:
        return (0, event1)
    else:
        return (1, event2)


def bin_merge[T](trace1: Trace[T], trace2: Trace[T]) -> Trace[T]:
    new_trace = Trace[T]()

    left = trace1.get()
    right = trace2.get()
    while left or right:
        older_event = bin_older(left, right)
        if older_event is not None:
            which, event = older_event
            new_trace.put(event)
            if which == 0:
                left = trace1.get()
            else:
                right = trace2.get()

    return new_trace
