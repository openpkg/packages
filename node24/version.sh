#!/bin/sh
PATH=/openpkg/bin:$PATH
NODE=node24 /openpkg/bin/node -e 'console.log(process.versions)'
