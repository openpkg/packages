#!/bin/sh
PATH=/openpkg/bin:$PATH
NODE=node15 /openpkg/bin/node -e 'console.log(process.versions)'
