/*
 * gcc -ldl -shared -o open.so open.c
 * LD_PRELOAD=/path/to/open.so
 * export LD_PRELOAD
 */

#include <features.h>
#define __USE_GNU
#include <dlfcn.h>
#undef __USE_GNU
#include <stdio.h>
#include <string.h>

int __open(const char *path, int flags) {
    if(strcmp(path, "/etc/sav.conf") == 0)
        path = "@l_prefix@/etc/sav/sav.conf";

    int (*orig_func) (const char *, int) = dlsym(RTLD_NEXT, "__open");

    return orig_func(path, flags);
}

