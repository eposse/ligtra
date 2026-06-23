# Standard Library
from datetime import datetime
from pprint import pprint

# ligtra
from ligtra.traces import Event, Tag, Trace, bin_merge


def trace_from_list(lst: list[tuple[int, str]]) -> Trace[None]:
    return Trace([Event(datetime.fromordinal(i), tag=Tag(lbl)) for i, lbl in lst])


t = trace_from_list([(2, "a1"), (3, "a2"), (6, "a3")])
print(f"t = {t}")
print("t = ")
print(str(t))
print("t = ")
pprint(t)
