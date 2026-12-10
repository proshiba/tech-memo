SUPPORTED_URL_SCHEMES = {"http", "https", "ftp", "ws", "wss"}


def is_supported_url_scheme(scheme: str) -> bool:
    return scheme.lower() in SUPPORTED_URL_SCHEMES
