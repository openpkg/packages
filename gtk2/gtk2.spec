##
##  gtk2.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2002 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2002 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2002 Ralf S. Engelschall <rse@engelschall.com>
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

#   FIXME: rse: | on "make install": cannot load module
#   FIXME: rse: | /tmp/rse/openpkg/gtk+-2.2.1/modules/input/im-am-et.la:
#   FIXME: rse: | /tmp/rse/openpkg/gtk+-2.2.1/modules/input/.libs/: inva

#   package version
%define       V_gtk         2.2.1
%define       V_gtk_major   2.2
%define       V_glib_major  2.2
%define       V_pango_major 1.2
%define       V_atk_major   1.2

#   package information
Name:         gtk2
Summary:      The Gtk Toolkit Library (%{V_gtk_major})
URL:          http://www.gtk.org/
Vendor:       The Gtk Project
Packager:     The OpenPKG Project
Distribution: OpenPKG [JUNK]
Group:        XWindow
License:      GPL
Version:      %{V_gtk}
Release:      20030305

#   list of sources
Source0:      ftp://ftp.gtk.org/pub/gtk/v%{V_gtk_major}/gtk+-%{V_gtk}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20021218, glib2 >= %{V_glib_major}, pango >= %{V_pango_major}, atk >= %{V_atk_major}, X11, png, jpeg, tiff, gettext
PreReq:       OpenPKG, openpkg >= 20021218, glib2 >= %{V_glib_major}, pango >= %{V_pango_major}, atk >= %{V_atk_major}, X11, png, jpeg, tiff, gettext
AutoReq:      no
AutoReqProv:  no

%description
    Gtk+ is a multi-platform toolkit for creating graphical user
    interfaces. Offering a complete set of widgets, Gtk+ is suitable for
    projects ranging from small one-off projects to complete application
    suites.

    Options: none

%prep
    %setup -q -n gtk+-%{version}

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags tiff}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lintl" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-x \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
        --with-glib-prefix=%{l_prefix} \
        --enable-nls \
        --with-native-locale=no \
        --enable-shm \
        --disable-debug \
        --disable-rebuilds \
        --disable-shared \
        --enable-static
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/themes
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/share/aclocal' \
        '%not %dir %{l_prefix}/lib/pkgconfig'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

