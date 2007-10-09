
PREFIX  = @l_prefix@
LIBDIR  = $(PREFIX)/lib/cracklib
DICTDIR = $(PREFIX)/share/cracklib
FORMAT  = $(PREFIX)/sbin/cracklib-format
PACKER  = $(PREFIX)/sbin/cracklib-packer

all:
	$(FORMAT) $(DICTDIR)/*.txt | $(PACKER) $(LIBDIR)/pw_dict

