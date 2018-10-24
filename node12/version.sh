#!/bin/sh
PATH=/openpkg/bin:$PATH
NODE=node12 /openpkg/bin/node -e 'console.log(process.versions)'
