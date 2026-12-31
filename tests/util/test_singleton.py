from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from time import sleep

from freqtrade.util.singleton import SingletonMeta


def test_singleton_concurrent_initialization():
    barrier = Barrier(8)
    created = []

    class Example(metaclass=SingletonMeta):
        def __init__(self):
            sleep(0.01)
            created.append(self)

    def construct(_):
        barrier.wait(timeout=5)
        return Example()

    with ThreadPoolExecutor(max_workers=8) as pool:
        instances = list(pool.map(construct, range(8)))

    assert len(created) == 1
    assert all(instance is created[0] for instance in instances)
