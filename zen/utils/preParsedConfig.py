#
# <! preParsedConfig.py !>
#

from . import ymlHelper

_CONFIG = ymlHelper.load("assets/configuration.yml")
if _CONFIG is None:
    raise RuntimeError("Не удалось загрузить файл конфигурации!")

_PREFIX = _CONFIG.get("zen", {}).get("prefix")
_DEBUG = _CONFIG.get("zen", {}).get("debug")

_SESSION_NAME = _CONFIG.get("creds", {}).get("session-name")
_API_ID = _CONFIG.get("creds", {}).get("id")
_API_HASH = _CONFIG.get("creds", {}).get("hash")
