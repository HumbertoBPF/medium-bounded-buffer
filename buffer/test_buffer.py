import pytest

from buffer.buffer import Buffer


def test_buffer_out_of_capacity():
    with pytest.raises(OverflowError) as exception:
        buffer = Buffer(capacity=1)
        buffer.publish("First message")
        buffer.publish("Second message")
        assert str(exception) == "Capacity was exceeded"


def test_buffer_publish():
    buffer = Buffer(capacity=1)
    buffer.publish("Test message")


def test_buffer_consume():
    buffer = Buffer(capacity=1)
    buffer.publish("Test message")
    assert buffer.consume() == "Test message"


def test_buffer_consume_from_empty_buffer():
    with pytest.raises(IndexError):
        buffer = Buffer(capacity=1)
        buffer.consume()
