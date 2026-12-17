import asyncio
from collections.abc import Awaitable, Callable
import logging
import typing

from faststream import FastStream, AckPolicy
from faststream.nats import JStream, NatsBroker, NatsMessage


class NatsConsumer:
    def __init__(  # noqa: PLR0913
        self,
        broker: NatsBroker,
        worker: Callable[[dict[str, typing.Any]], Awaitable[None]],
        stream: str,
        durable: str,
        subject: str,
        logger: logging.Logger | None = None,
    ) -> None:
        self.logger = logging.getLogger() if logger is None else logger
        self.worker = worker
        self._app = FastStream(broker)
        broker.subscriber(
            subject,
            stream=JStream(stream, subjects=[subject], declare=False),
            durable=durable,
            pull_sub=True,
            ack_policy=AckPolicy.MANUAL,
        )(self.worker_wrapper)

    async def worker_wrapper(
        self, message: dict[str, typing.Any], msg: NatsMessage
    ) -> None:
        try:
            await self.worker(message)
            await msg.ack()
        except Exception as e:  # noqa: BLE001
            self.logger.warning('worker function failed with error %s', e)
            await msg.nack()

    async def consume(self) -> None:
        try:
            await self._app.run()
        finally:
            await asyncio.shield(self._app.stop())
