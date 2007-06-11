##
##  gtk.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
##
##  Permission to use, copy, modify, and distribute this software for
##  any purpose with or without fee is hereby granted, provided that
##  the above copyright notice and this permission notice appear in all
##  copies.
##
##  THIS SOFTWARE IS PROVIDED ``AS IS'' AND ANY EXPRESSED OR IMPLIED
##  WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF
##  MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED.
##  IN NO EVENT SHALL THE AUTHORS AND COPYRIGHT HOLDERS AND THEIR
##  CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
##  SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
##  LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF
##  USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND
##  ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
##  OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT
##  OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF
##  SUCH DAMAGE.
##

#   package information
Name:         gtk
Summary:      The Gtk Toolkit Library
URL:          http://www.gtk.org/
Vendor:       The Gtk Project
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        XWindow
License:      GPL
Version:      1.2.10
Release:      20070611

#   list of sources
Source0:      ftp://ftp.gtk.org/pub/gtk/v1.2/gtk+-%{version}.tar.gz
Patch0:       gtk.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, glib, X11, config
PreReq:       OpenPKG, openpkg >= 20040130, glib, X11
AutoReq:      no
AutoReqProv:  no

%description
    The toolkit library Gtk.

%track
    prog gtk = {
        version   = %{version}
        url       = ftp://ftp.gtk.org/pub/gtk/
        regex     = (v1.2)\b
        url       = ftp://ftp.gtk.org/pub/gtk/__NEWVER__/
        regex     = gtk\+-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n gtk+-%{version}
    %patch -p0
    %{l_prefix}/bin/config install .

%build
    %{l_shtool} subst -e "s;/gtk-1.2;/gtk;g" \
        gtk-config.in gdk.pc.in gdk/Makefile.in gtk/Makefile.in
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-x \
        --x-includes=`%{l_rc} --query x11_incdir` \
        --x-libraries=`%{l_rc} --query x11_libdir` \
        --with-glib-prefix=%{l_prefix} \
        --disable-nls \
        --with-native-locale=no \
        --enable-shm \
        --disable-debug \
        --disable-rebuilds \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/etc/gtk
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/themes
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/share/aclocal'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

