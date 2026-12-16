#!/bin/sh
set -eu

if [ -z "${SECRET_KEY:-}" ] && [ ! -s /data/secret-key ]; then
    (
        umask 077
        python -c 'import secrets; print(secrets.token_hex(32))' > /data/secret-key.tmp
    )
    mv /data/secret-key.tmp /data/secret-key
fi

python manage.py migrate --noinput
exec "$@"
