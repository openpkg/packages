#!/bin/sh
PATH=/openpkg/bin:$PATH
NODE=node14 /openpkg/bin/node -e 'console.log(process.versions)'
