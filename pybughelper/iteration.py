def loop_through(iterable, func):
  iterator = iter(iterable)
  while True:
    try:
      func(next(iterator))
    except StopIteration:
      break
