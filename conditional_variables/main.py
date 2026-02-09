import threading
from typing import List

from buffer.buffer import Buffer

lock: threading.Lock = threading.Lock()

has_space: threading.Condition = threading.Condition(lock=lock)
has_message: threading.Condition = threading.Condition(lock=lock)

n: int = 100

threads: List[threading.Thread] = []

BUFFER_CAPACITY: int = 3
buffer: Buffer = Buffer(capacity=BUFFER_CAPACITY)


def consumer_task():
    lock.acquire()
    while len(buffer) == 0:
        has_message.wait()
    buffer.consume()
    has_space.notify()
    lock.release()


def producer_task(i: int):
    lock.acquire()
    while len(buffer) == BUFFER_CAPACITY:
        has_space.wait()
    buffer.publish("Message produced at iteration number " + str(i))
    has_message.notify()
    lock.release()


def consumer():
    for i in range(n):
        consumer_thread = threading.Thread(target=consumer_task, args=())
        threads.append(consumer_thread)
        consumer_thread.start()


def producer():
    for i in range(n):
        producer_thread = threading.Thread(target=producer_task, args=(i,))
        threads.append(producer_thread)
        producer_thread.start()


if __name__ == "__main__":
    consumer()
    producer()

    for thread in threads:
        thread.join()

    buffer.plot()
