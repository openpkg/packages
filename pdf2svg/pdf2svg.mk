
PREFIX    = /openpkg

CC        = $(PREFIX)/bin/cc
PKGCONFIG = $(PREFIX)/bin/pkg-config

CFLAGS   = `$(PKGCONFIG) poppler-glib --cflags-only-other` `$(PKGCONFIG) cairo-svg --cflags-only-other` `$(PKGCONFIG) glib-2.0 --cflags-only-other`
CPPFLAGS = `$(PKGCONFIG) poppler-glib --cflags-only-I`     `$(PKGCONFIG) cairo-svg --cflags-only-I`     `$(PKGCONFIG) glib-2.0 --cflags-only-I`
LDFLAGS  = `$(PKGCONFIG) poppler-glib --libs-only-other`   `$(PKGCONFIG) cairo-svg --libs-only-other`   `$(PKGCONFIG) glib-2.0 --libs-only-other`
LIBS     = `$(PKGCONFIG) poppler-glib --libs-only-l`       `$(PKGCONFIG) cairo-svg --libs-only-l`       `$(PKGCONFIG) glib-2.0 gio-2.0 --libs-only-l` -lstdc++ -lopenjp2 -ljpeg -ltiff -llcms2

pdf2svg: pdf2svg.c
	$(CC) $(CFLAGS) $(CPPFLAGS) -o pdf2svg pdf2svg.c $(LDFLAGS) $(LIBS)

