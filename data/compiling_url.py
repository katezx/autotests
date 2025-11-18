from config import get_host_config


class Path:
    @staticmethod
    def language_path(language, patch=None):
        host = get_host_config()
        if host.endswith('/'):
            host = host[:-1]
        if patch is None:
            url = host + "/en" if language == 'en' else host
        else:
            url = host + "/en" + patch if language == 'en' else host + patch
        return url
