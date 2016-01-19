
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>
#include <errno.h>

#define NODE PREFIX "/libexec/node4/node"

int main(int argn, char **argv)
{
    if ((argv[0] = getenv("NODE")) == NULL)
        argv[0] = NODE;
    else if (strcmp(argv[0], "node") == 0)
        argv[0] = NODE;
    if (getenv("NODE") != NULL)
        unsetenv("NODE");
    if (execvp(argv[0], argv) == -1) {
        fprintf(stderr, "node: ERROR: failed to execute \"%s\": %s\n", argv[0], strerror(errno));
        exit(1);
    }
    return 0;
}

