#!/bin/sh
PATH=/openpkg/bin:$PATH
NODE=node17 /openpkg/bin/node -e 'console.log(process.versions)'
