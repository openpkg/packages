##
##  trac.wsgi -- Apache WSGI Frontend Script
##

import sys
sys.stdout = sys.stderr

import os
os.environ['TRAC_ENV_PARENT_DIR'] = '@l_prefix@/var/trac/env'
os.environ['PYTHON_EGG_CACHE']    = '@l_prefix@/var/trac/cache'

import trac.web.main
application = trac.web.main.dispatch_request

