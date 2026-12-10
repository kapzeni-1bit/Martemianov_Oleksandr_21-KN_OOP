"""Задача 9.3: ConfigError та ланцюжки винятків через raise ... from."""


class ConfigError(Exception):
    """Помилка конфігурації; key — ключ, до якого належить помилка."""

    def __init__(self, message, key=None):
        self.key = key
        self.message = message
        super().__init__(message)


def load_port(config):
    """Повертає порт із config['port'] (1..65535).

    KeyError і ValueError перетворюються на ConfigError із збереженням
    причини в __cause__.
    """
    try:
        raw = config["port"]
    except KeyError as e:
        raise ConfigError("відсутній ключ 'port'", key="port") from e
    try:
        port = int(raw)
    except (ValueError, TypeError) as e:
        raise ConfigError(f"порт не є числом: {raw!r}", key="port") from e
    if not 1 <= port <= 65535:
        raise ConfigError(f"порт поза діапазоном 1..65535: {port}", key="port")
    return port


if __name__ == "__main__":
    for cfg in ({"port": "8080"}, {}, {"port": "abc"}, {"port": 70000}):
        try:
            print(load_port(cfg))
        except ConfigError as e:
            print("ConfigError:", e, "| cause:", repr(e.__cause__))
