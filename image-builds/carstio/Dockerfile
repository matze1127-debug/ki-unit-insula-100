FROM php:8.4-fpm-alpine AS app

RUN apk add --no-cache \
      icu-dev libzip-dev libpng-dev libjpeg-turbo-dev freetype-dev \
      libpq-dev mariadb-connector-c-dev libsodium-dev oniguruma-dev \
      git unzip \
    && docker-php-ext-configure gd --with-freetype --with-jpeg \
    && docker-php-ext-install -j"$(getconf _NPROCESSORS_ONLN)" \
         intl mbstring pdo_mysql pdo_pgsql zip gd sodium opcache

COPY --from=composer:2 /usr/bin/composer /usr/bin/composer
WORKDIR /app
COPY . /app

RUN composer install --no-dev --no-interaction --prefer-dist --optimize-autoloader \
    && mkdir -p /app/var/storage /app/var/cache /app/var/log \
    && chown -R www-data:www-data /app/var

FROM app AS runtime
COPY --from=caddy:2.11.9-alpine /usr/bin/caddy /usr/bin/caddy
RUN apk add --no-cache supervisor ca-certificates
COPY .kiunit/Caddyfile /etc/caddy/Caddyfile
COPY .kiunit/supervisord.conf /etc/supervisor/conf.d/kiunit.conf
COPY .kiunit/entrypoint.sh /usr/local/bin/kiunit-entrypoint
RUN chmod 0755 /usr/local/bin/kiunit-entrypoint

ENV APP_ENV=prod APP_DEBUG=0
EXPOSE 8080
ENTRYPOINT ["/usr/local/bin/kiunit-entrypoint"]
