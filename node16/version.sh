#!/bin/sh
PATH=/openpkg/bin:$PATH
NODE=node16 /openpkg/bin/node -e 'console.log(process.versions)'
