from collections import deque


class Buffer:
    def __init__(self, capacity: int):
        self.__buffer: deque = deque()
        self.__capacity: int = capacity

    def publish(self, message: str):
        print("Publishing message =", message)
        self.__buffer.append(message)
        current_capacity = len(self.__buffer)
        print("Buffer size after publish =", current_capacity)
        if current_capacity > self.__capacity:
            raise OverflowError("Capacity was exceeded")

    def consume(self) -> str:
        message = self.__buffer.popleft()
        print("Processing message =", message)
        print("Buffer size after processing =", len(self.__buffer))
        return message

    def __len__(self):
        return len(self.__buffer)
