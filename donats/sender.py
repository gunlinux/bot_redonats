import logging
from typing import Protocol

from faststream.nats import NatsBroker

from donats.publisher import Publisher
from donats.queue_models import FQueueEvent, FQueueMessage


logger = logging.getLogger(__name__)


class SenderProtocol(Protocol):
    async def send_message(
        self,
        message: str,
        source: str = '',
    ) -> None: ...


class Sender(SenderProtocol):
    def __init__(
        self,
        subject_name: str,
        broker: NatsBroker | None,
        source: str = '',
    ) -> None:
        self.publisher = (
            Publisher(broker=broker, subject=subject_name)
            if broker and subject_name
            else None
        )
        self.source = source

    async def send_message(
        self,
        message: str,
        source: str = '',
    ) -> None:
        new_message = FQueueMessage(
            event='mssg',
            source=source or self.source,
            data=FQueueEvent(
                event_type='mssg',
                message=message,
            ),
        )
        if self.publisher:
            await self.publisher.publish(new_message)
