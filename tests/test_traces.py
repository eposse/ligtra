# Standard Library
from datetime import datetime

# ligtra
from ligtra.traces import Event, Tag, Trace, bin_merge


def trace_from_list(lst: list[tuple[int, str]]) -> Trace[None]:
    return Trace([Event(datetime.fromordinal(i), tag=Tag(lbl)) for i, lbl in lst])


def test_str() -> None:
    t = trace_from_list([(2, "a1"), (3, "a2"), (6, "a3")])
    print("begin testing str")
    s = str(t)
    assert s == "Trace([ev(2, 'a1'), ev(3, 'a2'), ev(6, 'a3')])"

def test_event_comp() -> None:
    ev1 : Event[None] = Event(datetime.fromordinal(2), tag=Tag("a1"))
    ev2 : Event[None] = Event(datetime.fromordinal(1), tag=Tag("b1"))
    assert ev2 <= ev1
    assert ev2 < ev1
    assert ev1 >= ev2 
    assert ev1 > ev2
    assert ev1 != ev2 

def test_merge() -> None:
    t1 = trace_from_list([(2, "a1"), (3, "a2"), (6, "a3")])
    t2 = trace_from_list([(1, "b1"), (4, "b2"), (5, "b3")])
    print("begin testing merge")
    print()
    print(f"t1 = {t1}")
    print(f"t2 = {t2}")
    mt = bin_merge(t1, t2)
    print()
    print(f"mt = {mt}")
    assert list(iter(mt)) == sorted(iter(mt))
