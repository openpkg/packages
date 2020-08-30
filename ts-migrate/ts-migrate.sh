#!/bin/sh

NODE_PATH=@l_prefix@/lib/ts-migrate
export NODE_PATH

exec @l_prefix@/bin/node \
    @l_prefix@/lib/ts-migrate/ts-migrate/build/cli.js \
    ${1+"$@"}

