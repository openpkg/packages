##
##  glade.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_major 3
%define       V_minor 2
%define       V_micro 0

#   package information
Name:         glade
Summary:      Gtk+ User Interface Builder
URL:          http://glade.gnome.org/
Vendor:       GNOME
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        XWindow
License:      GPL
Version:      %{V_major}.%{V_minor}.%{V_micro}
Release:      20070418

#   list of sources
Source0:      http://ftp.gnome.org/pub/GNOME/sources/glade%{V_major}/%{V_major}.%{V_minor}/glade%{V_major}-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030103, pkgconfig
PreReq:       OpenPKG, openpkg >= 20030103
BuildPreReq:  X11, gtk2, libxml, fontconfig
PreReq:       X11, gtk2, libxml, fontconfig
AutoReq:      no
AutoReqProv:  no

%description
    Glade is a free user interface builder for GTK+. The user interfaces
    designed in Glade are saved as XML, and by using the libglade
    library these can be loaded by applications dynamically as needed.
    (Glade can also generate C code, though this isn't recommended for
    large applications.)

%track
    prog glade = {
        version   = %{version}
        url       = http://ftp.gnome.org/pub/GNOME/sources/glade%{V_major}/
        regex     = (%{V_major}.\d+)/
        url       = http://ftp.gnome.org/pub/GNOME/sources/glade%{V_major}/__NEWVER__/
        regex     = glade%{V_major}-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q -n glade%{V_major}-%{version}

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/glade \
        --datadir=%{l_prefix}/share/glade \
        --with-x \
        --x-includes=`%{l_prefix}/etc/openpkg rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/openpkg rc --query x11_libdir` \
        --disable-gnome \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/locale
    ln  $RPM_BUILD_ROOT%{l_prefix}/bin/glade-* \
        $RPM_BUILD_ROOT%{l_prefix}/bin/glade
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

