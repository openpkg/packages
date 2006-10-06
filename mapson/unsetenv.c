
#ifndef HAVE_UNSETENV
#ifdef HAVE_CONFIG_H
#include "config.h"
#endif
#include <sys/types.h>
#include <stdlib.h>
#include <string.h>

extern char **environ;

void unsetenv(const char *kszName)
{
    int nLen;
    const char *kszTail;
    char **ppEnv;

    if (kszName == 0 || environ == 0)
        return;
    for (kszTail = kszName; *kszTail && *kszTail != '='; kszTail++)
        /* noop */;
    nLen = kszTail - kszName;
    for (ppEnv = environ; *ppEnv != 0; ppEnv++)
        if (strncmp(*ppEnv, kszName, nLen) == 0 && (*ppEnv)[nLen] == '=')
            break;
    while (*ppEnv != 0) {
        *ppEnv = *(ppEnv + 1);
        ppEnv++;
    }
}
#endif /* !HAVE_UNSETENV */

