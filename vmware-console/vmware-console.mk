
CC       = gcc
CPPFLAGS = 
CFLAGS   = -Wall -fpic
LD       = gcc
LDFLAGS  = -shared
LIBS     = -ldl

all: vmware-console.so

vmware-console.o: vmware-console.c
	$(CC) $(CFLAGS) $(CPPFLAGS) -c -o vmware-console.o vmware-console.c

vmware-console.so: vmware-console.o
	$(LD) $(LDFLAGS) -o vmware-console.so vmware-console.o $(LIBS)

clean:
	rm -f vmware-console.so vmware-console.o

