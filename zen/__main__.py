#
# <! __main__.py !>
#

import sys, os, subprocess
from .utils import staticApi, regUserbot, regClient, loader, plData

if __name__ == "__main__":
    api = staticApi._get_api_instance()

    @api.command("rs")
    async def restart(event):
        await event.edit("Рестарт...")
        python = sys.executable
        subprocess.Popen([python, "-m", "zen"])
        os._exit(0)

    @api.command("sht")
    async def shutdown(event):
        await event.edit("Выключение.")
        await regClient.client.disconnect()

    loader = loader.pluginLoader(api, plData)
    loader.load_plugins()
    _ = regUserbot._(api)
    _.run()
