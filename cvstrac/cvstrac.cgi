#!/bin/sh
PATH="@l_prefix@/bin:$PATH"; export PATH
exec @l_prefix@/bin/cvstrac cgi @l_prefix@/var/cvstrac
