##
##  gdk-pixbuf.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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

#   package versions
%define       V_major 0.22
%define       V_minor 0

#   package information
Name:         gdk-pixbuf
Summary:      Gtk Pixel Buffer Library
URL:          http://developer.gnome.org/arch/imaging/gdkpixbuf.html/
Vendor:       The Gnome Project
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        XWindow
License:      GPL
Version:      %{V_major}.%{V_minor}
Release:      20040706

#   list of sources
Source0:      ftp://ftp.gnome.org/pub/GNOME/sources/gdk-pixbuf/%{V_major}/gdk-pixbuf-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, glib, gtk, png, jpeg, tiff, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130, X11, glib, gtk, png, jpeg, tiff
AutoReq:      no
AutoReqProv:  no

%description
    The Gtk/Gdk pixel buffer library for reading images.

%track
    prog gdk-pixbuf = {
        version   = %{version}
        url       = http://ftp.gnome.org/pub/GNOME/sources/gdk-pixbuf/
        regex     = "href=\"(\\d+.\\d+)/\">"
        url       = http://ftp.gnome.org/pub/GNOME/sources/gdk-pixbuf/__NEWVER__/
        regex     = gdk-pixbuf-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags tiff glib}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-x \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
        --with-glib-prefix=%{l_prefix} \
        --with-gtk-prefix=%{l_prefix} \
        --disable-gtk-doc \
        --enable-shared
    %{l_shtool} subst \
        -e 's;^\(GLIB_LIBS[^=]=\).*;\1;' \
        gdk-pixbuf/Makefile
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/gdk-pixbuf/loaders/*.la
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/gdk-pixbuf/loaders/*.a
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/*.s[ol]*
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/gnome*
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/gnome
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/share/aclocal'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

