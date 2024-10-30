#!/bin/sh
PATH=/openpkg/bin:$PATH
NODE=node23 /openpkg/bin/node -e 'console.log(process.versions)'
