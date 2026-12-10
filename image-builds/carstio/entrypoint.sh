#!/bin/sh
set -eu

: "${DATABASE_URL:?DATABASE_URL is required}"
: "${APP_SECRET:?APP_SECRET is required}"

cd /app
php bin/console doctrine:migrations:migrate -n --allow-no-migration

# Deliberately do not load doctrine fixtures in production.
exec /usr/bin/supervisord -c /etc/supervisor/conf.d/kiunit.conf
