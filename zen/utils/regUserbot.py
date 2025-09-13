#
# <! regUserbot.py !>
#

import asyncio
from . import regClient

class _:
    def __init__(self, api):
        self.api = api

    async def _main(self):
        await regClient.client.start()
        await self.api._init_owner()
        self.api._start_worker()
        await regClient.client.run_until_disconnected()

    def run(self):
        asyncio.run(self._main())
