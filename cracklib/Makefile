
PREFIX  = @l_prefix@
LIBDIR  = $(PREFIX)/lib/cracklib
DICTDIR = $(PREFIX)/share/cracklib
MKDICT  = $(PREFIX)/sbin/cracklib-mkdict
PACKER  = $(PREFIX)/sbin/cracklib-packer

all:
	$(MKDICT) $(DICTDIR)/*.txt | $(PACKER) $(LIBDIR)/pw_dict

