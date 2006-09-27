#!/bin/sh
PATH="@l_prefix@/bin:$PATH"; export PATH
exec @l_prefix@/bin/@l_scm@trac cgi @l_prefix@/var/cvstrac
