#!/bin/sh
exec @l_prefix@/bin/php \
    @l_prefix@/lib/php-composer/composer.phar \
    ${1+"$@"}
