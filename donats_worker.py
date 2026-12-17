import asyncio

from donats.handlers import DonatEventHandler
from donats import settings
from donats.utils import logger_setup
from donats.sender import Sender

from faststream.nats import NatsBroker
from donats.consumer import NatsConsumer


logger = logger_setup(__name__)
logger.info('Donats worker service started')


async def main() -> None:
    broker = NatsBroker(settings.nats_url)
    sender = Sender(broker=broker, subject_name=settings.TWITCH_OUT_SUBJECT)
    donat_handler: DonatEventHandler = DonatEventHandler(
        sender=sender,
        admin='gunlinux',
    )
    await NatsConsumer(
        broker=broker,
        worker=donat_handler.on_message,
        stream=settings.DONATIONS_STREAM,
        durable=settings.DONATIONS_CONSUMER,
        subject=settings.DONATIONS_SUBJECT,
    ).consume()


if __name__ == '__main__':
    asyncio.run(main())
