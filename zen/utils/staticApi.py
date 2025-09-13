#
# <! staticApi.py !>
#

import asyncio
from telethon import events
from telethon.errors import FloodWaitError
from . import regClient, preParsedConfig

class API:
    def __init__(self, client, prefix, owner_id=None):
        self.client = client
        self.prefix = prefix
        self.commands = {}
        self.queue = asyncio.Queue()
        self.owner_id = None
        self.worker_task = None

    async def _init_owner(self):
            me = await self.client.get_me()
            self.owner_id = me.id

    def _start_worker(self):
            if not self.worker_task:
                self.worker_task = asyncio.create_task(self._worker())

    def command(self, name):
        def decorator(func):
            self.commands[name] = func
            pattern = fr"^{self.prefix}{name}(?:\s+(.*))?$"
            @self.client.on(events.NewMessage(pattern=pattern))
            async def wrapper(event):
                if self.owner_id and event.sender_id != self.owner_id:
                    return
                await self.queue.put((func, event))
            return func
        return decorator

    async def _worker(self):
        while True:
            func, event = await self.queue.get()
            try:
                await func(event)
                await asyncio.sleep(1)
            except SystemExit:
                        raise
            except FloodWaitError as e:
                await asyncio.sleep(e.seconds + 1)
                await func(event)
            finally:
                self.queue.task_done()

def _get_api_instance():
    return API(regClient.client, preParsedConfig._PREFIX)
