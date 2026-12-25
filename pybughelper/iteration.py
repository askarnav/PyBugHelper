def loop_through(iterable, func):
    try:
        iterator = iter(iterable)
        while True:
            try:
                func(next(iterator))
            except StopIteration:
                break
    except Exception:
        if Exception is StopIteration:
            pass
        else:
            raise PyBug(Exception)

class PyBug(Exception):
    pass