from collections import deque

from utils.plot import PlotMixin


class Buffer(PlotMixin):
    def __init__(self, capacity: int):
        super().__init__()
        self.__buffer: deque = deque()
        self.__capacity: int = capacity

    def publish(self, message: str):
        print("Publishing message =", message)
        self.__buffer.append(message)
        current_capacity = len(self.__buffer)
        print("Buffer size after publish =", current_capacity)
        if current_capacity > self.__capacity:
            raise OverflowError("Capacity was exceeded")
        self._record(len(self))

    def consume(self) -> str:
        message = self.__buffer.popleft()
        print("Processing message =", message)
        print("Buffer size after processing =", len(self.__buffer))
        self._record(len(self))
        return message

    def __len__(self):
        return len(self.__buffer)
