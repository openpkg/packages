#!/bin/sh
PATH=/openpkg/bin:$PATH
NODE=node13 /openpkg/bin/node -e 'console.log(process.versions)'
