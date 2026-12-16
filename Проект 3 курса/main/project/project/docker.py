from .settings import *

DATA_DIR = Path('/data')
SECRET_KEY = SECRET_KEY or (DATA_DIR / 'secret-key').read_text(encoding='utf-8').strip()

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': DATA_DIR / 'db.sqlite3',
    },
}
CHANNEL_LAYERS = {'default': {'BACKEND': 'channels.layers.InMemoryChannelLayer'}}
MEDIA_ROOT = DATA_DIR / 'media'
