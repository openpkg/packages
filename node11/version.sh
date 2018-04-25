#!/bin/sh
PATH=/openpkg/bin:$PATH
NODE=node11 /openpkg/bin/node -e 'console.log(process.versions)'
