#!/bin/sh
PATH=/openpkg/bin:$PATH
NODE=node22 /openpkg/bin/node -e 'console.log(process.versions)'
