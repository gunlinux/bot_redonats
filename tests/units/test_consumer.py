import asyncio
from unittest.mock import AsyncMock, Mock, patch

import pytest

from donats.consumer import NatsConsumer


def make_consumer() -> tuple[NatsConsumer, Mock]:
    broker = Mock()
    with patch('donats.consumer.FastStream') as faststream_cls:
        app = faststream_cls.return_value
        app.run = AsyncMock()
        app.stop = AsyncMock()
        consumer = NatsConsumer(
            broker=broker,
            worker=AsyncMock(),
            stream='DONATIONS',
            durable='donats-worker',
            subject='donations.events',
        )
    return consumer, app


async def test_consume_stops_app_on_normal_exit() -> None:
    consumer, app = make_consumer()

    await consumer.consume()

    app.run.assert_awaited_once()
    app.stop.assert_awaited_once()


async def test_consume_stops_app_on_cancellation() -> None:
    consumer, app = make_consumer()
    app.run.side_effect = asyncio.CancelledError()

    with pytest.raises(asyncio.CancelledError):
        await consumer.consume()

    app.stop.assert_awaited_once()


async def test_worker_exception_nacks() -> None:
    broker = Mock()
    with patch('donats.consumer.FastStream'):
        consumer = NatsConsumer(
            broker=broker,
            worker=AsyncMock(side_effect=RuntimeError('boom')),
            stream='DONATIONS',
            durable='donats-worker',
            subject='donations.events',
        )
    msg = Mock(ack=AsyncMock(), nack=AsyncMock(), reject=AsyncMock())

    await consumer.worker_wrapper({'event': 'x'}, msg)

    msg.nack.assert_awaited_once()
    msg.ack.assert_not_awaited()
    msg.reject.assert_not_awaited()
