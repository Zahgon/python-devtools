from time import perf_counter

__all__ = ('Timer',)

MYPY = False
if MYPY:
    from typing import Any, List, Optional

# required for type hinting because I (stupidly) added methods called `str`
StrType = str


class TimerResult:
    def __init__(self, name: 'Optional[str]' = None, verbose: bool = True) -> None:
        self._name = name
        self.verbose = verbose
        self.finish: 'Optional[float]' = None
        self.start = perf_counter()

    def capture(self) -> None:
        pass

    def elapsed(self) -> float:
        pass

    def str(self, dp: int = 3) -> StrType:
        pass

    def __str__(self) -> StrType:
        return self.str()


_SUMMARY_TEMPLATE = '{count} times: mean={mean:0.{dp}f}s stdev={stddev:0.{dp}f}s min={min:0.{dp}f}s max={max:0.{dp}f}s'


class Timer:
    def __init__(self, name: 'Optional[str]' = None, verbose: bool = True, file: 'Any' = None, dp: int = 3) -> None:
        self.file = file
        self.dp = dp
        self._name = name
        self._verbose = verbose
        self.results: 'List[TimerResult]' = []

    def __call__(self, name: 'Optional[str]' = None, verbose: 'Optional[bool]' = None) -> 'Timer':
        if name:
            self._name = name
        if verbose is not None:
            self._verbose = verbose
        return self

    def start(self, name: 'Optional[str]' = None, verbose: 'Optional[bool]' = None) -> 'Timer':
        pass

    def capture(self, verbose: 'Optional[bool]' = None) -> 'TimerResult':
        pass

    def summary(self, verbose: bool = False) -> 'List[float]':
        pass

    def __enter__(self) -> 'Timer':
        self.start()
        return self

    def __exit__(self, *args: 'Any') -> None:
        self.capture()
