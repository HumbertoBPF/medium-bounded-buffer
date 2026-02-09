from datetime import datetime
import matplotlib.pyplot as plt


class PlotMixin:
    def __init__(self):
        self.__number_of_messages = []
        self.__time = []
        self.__initial_time = datetime.now()

    def _record(self, number_of_messages):
        # Record the current number of messages
        self.__number_of_messages.append(number_of_messages)
        # Record the number of milliseconds for plotting purposes
        self.__time.append((datetime.now() - self.__initial_time).total_seconds() * 1000)

    def plot(self):
        fig, ax = plt.subplots()
        ax.plot(self.__time, self.__number_of_messages)
        ax.set_title("Evolution of the number of messages in the buffer")
        ax.set_xlabel("Time (milliseconds)")
        ax.set_ylabel("Number of messages")
        plt.show()
