from dataclasses import dataclass

from faststream.nats import NatsBroker

from donats.queue_models import FQueueMessage


@dataclass
class Publisher:
    subject: str
    broker: NatsBroker
    connected: bool = False

    async def publish(self, message: FQueueMessage) -> None:
        if not self.connected:
            await self.broker.connect()
            self.connected = True
        await self.broker.publish(message=message, subject=self.subject)
