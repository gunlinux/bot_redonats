from unittest.mock import AsyncMock

import pytest

from donats.publisher import Publisher
from donats.queue_models import FQueueEvent, FQueueMessage


class FakeBroker:
    def __init__(self) -> None:
        self.published: list[tuple] = []
        self.connect = AsyncMock()

    async def publish(self, message, subject: str = '', **kwargs) -> None:
        self.published.append((message, subject, kwargs))


@pytest.mark.asyncio
async def test_publisher_publishes_to_subject() -> None:
    broker = FakeBroker()
    publisher = Publisher(subject='twitch.out', broker=broker)
    message = FQueueMessage(
        event='mssg',
        data=FQueueEvent(event_type='mssg', message='hi'),
    )

    await publisher.publish(message)

    broker.connect.assert_awaited_once()
    assert len(broker.published) == 1
    published, subject, _ = broker.published[0]
    assert published == message
    assert subject == 'twitch.out'
