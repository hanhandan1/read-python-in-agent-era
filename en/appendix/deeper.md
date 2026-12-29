[简体中文](../../appendix/deeper.md) · [Contents](../SUMMARY.md)

# Inside CPython with five small questions

Use the 3.13 source as a guide to one implementation. Follow names rather than line numbers. Predict observable behavior in Python before reading C.

## 1 · What does get actually hide?

Open [example 19](../examples/019.py). Write a pair of columns for the lookup outcome and the returned object.

|State|Lookup|Result with a zero fallback|
|---|---|---|
|Missing|Miss|The supplied zero|
|Present with None|Hit|None|
|Present with zero|Hit|The stored zero|
|List used as key|Failure|TypeError before a normal miss|

In [dictobject.c](https://github.com/python/cpython/blob/3.13/Objects/dictobject.c) search for dict_get_impl. Follow hashing, lookup, the missing-entry branch and the error path. A fallback handles a miss. It cannot repair an unhashable key. Replacing brackets with get may suppress evidence of a broken required field.

## 2 · Two names and one allocation

`b = a` binds another name. Appending through b changes the shared list. Rebinding b releases that reference without erasing a. Compare both levels in [example 21](../examples/021.py). A shallow copy makes a new outer mapping. Its nested list can still be shared.

CPython uses reference counting and a collector for eligible cycles. A cycle can keep internal references alive after all outside names disappear. Deleting a name does not promise an immediate reduction in process memory. See [the collector](https://docs.python.org/3.13/library/gc.html) and [listobject.c](https://github.com/python/cpython/blob/3.13/Objects/listobject.c). A long-lived tool registry or cache may itself retain an object.

## 3 · Where did self come from?

Save `record = meter.add` in [example 44](../examples/044.py). Compare `record.__self__ is meter` and `record.__func__ is Meter.add`. A function stored on a class participates in descriptor lookup. Through an instance it can supply a bound method carrying both receiver and function. Passing another meter explicitly changes which state moves. Follow [the descriptor guide](https://docs.python.org/3.13/howto/descriptor.html).

## 4 · Which cache implementation runs?

At capacity two, request A, B, A and C. The second A refreshes recency, so C displaces B. Compare cache_info before and after reducing capacity in [example 118](../examples/118.py). Inspect [functools.py](https://github.com/python/cpython/blob/3.13/Lib/functools.py) for lru_cache and a later import of _lru_cache_wrapper. An accelerated binding can replace the earlier implementation. Continue in [the C module](https://github.com/python/cpython/blob/3.13/Modules/_functoolsmodule.c).

If a cache key contains only a question, a private answer could be reused across readers. Check audience, data revision and lifetime before reuse. Recheck authorization on a hit.

## 5 · Why does a line light up repeatedly?

A code object describes operations. Each active call has a frame containing its current position and local bindings. Loops revisit instructions. Recursion can create several frames for the same function and a generator can resume a suspended frame. [sys.settrace](https://docs.python.org/3.13/library/sys.html#sys.settrace) reports line events for the traced thread. A single source line can map to many instructions. Compare [dis](https://docs.python.org/3.13/library/dis.html) on the same interpreter version.

A tool name appearing in co_names proves only that the code references it. Check whether the branch ran and whether a tool receipt or effect exists.
