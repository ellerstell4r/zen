#
# <! regClient.py !>
#

from . import preParsedConfig
from telethon import TelegramClient

client = TelegramClient(
    preParsedConfig._SESSION_NAME
    , preParsedConfig._API_ID
    , preParsedConfig._API_HASH
)
