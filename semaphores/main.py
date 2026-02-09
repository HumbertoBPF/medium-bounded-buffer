import threading
from typing import List

from buffer.buffer import Buffer

BUFFER_CAPACITY: int = 3
buffer: Buffer = Buffer(capacity=BUFFER_CAPACITY)

lock: threading.Lock = threading.Lock()

available_entries: threading.Semaphore = threading.Semaphore(value=BUFFER_CAPACITY)
available_messages: threading.Semaphore = threading.Semaphore(value=0)

n: int = 100

threads: List[threading.Thread] = []


def consumer_task():
    available_messages.acquire()
    lock.acquire()
    buffer.consume()
    lock.release()
    available_entries.release()


def producer_task(i: int):
    available_entries.acquire()
    lock.acquire()
    buffer.publish("Message produced at iteration number " + str(i))
    lock.release()
    available_messages.release()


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
