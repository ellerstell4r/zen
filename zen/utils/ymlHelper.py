#
# <! ymlHelper.py !>
#

import yaml

def load(path: str):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)
    except FileNotFoundError:
        print(f"Файл не найден: {path}")
        return None
    except yaml.YAMLError as e:
        print(f"Ошибка парсинга YAML в {path}: {e}")
        return None
