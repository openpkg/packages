##
##  dia.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
%define       V_major 0.94
%define       V_minor %nil

#   package information
Name:         dia
Summary:      Graphical Diagram Editor
URL:          http://www.gnome.org/projects/dia/
Vendor:       GNOME
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Graphics
License:      GPL
Version:      %{V_major}
Release:      20050206

#   list of sources
Source0:      ftp://ftp.gnome.org/pub/gnome/sources/dia/%{V_major}/dia-%{V_major}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, perl, perl-xml
PreReq:       OpenPKG, openpkg >= 20040130, X11
BuildPreReq:  glib2, gtk2, pango, libart
PreReq:       glib2, gtk2, pango, libart
BuildPreReq:  libiconv, libxml, zlib, popt
PreReq:       libiconv, libxml, zlib, popt
AutoReq:      no
AutoReqProv:  no

%description
    Dia is designed to be much like the commercial Windows program
    'Visio'. It can be used to draw many different kinds of diagrams.
    It currently has special objects to help draw entity relationship
    diagrams, UML diagrams, flowcharts, network diagrams, and simple
    circuits. It is also possible to add support for new shapes by
    writing simple XML files, using a subset of SVG to draw the
    shape.  It can load and save diagrams to a custom XML format
    (gzipped by default, to save space), can export diagrams to EPS
    or SVG formats and can print diagrams (including ones that span
    multiple pages).

%track
    prog dia = {
        version   = %{V_major}
        url       = http://www.gnome.org/projects/dia/downld.html
        regex     = ftp://ftp.gnome.org/pub/gnome/sources/dia/(\d+(\.\d+)+)/
        url       = ftp://ftp.gnome.org/pub/gnome/sources/dia/__NEWVER__/
        regex     = dia-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n dia-%{V_major}

%build
    %{l_shtool} subst \
        -e 's;gtk_advancement=dia_talks_utf8;gtk_advancement=initial;g' \
        configure
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O} %{l_cppflags libxml2 libxml2/libxml}" \
    CPPFLAGS="%{l_cppflags libxml2 libxml2/libxml}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/dia \
        --with-gtk-prefix=%{l_prefix} \
        --with-libiconv-prefix=%{l_prefix} \
        --with-gdk-pixbuf-prefix=%{l_prefix} \
        --disable-freetype \
        --disable-shared \
        --disable-nls \
        --disable-gnome \
        --enable-db2html \
        --without-python \
        --enable-shared \
        --enable-static
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"

    #   FIXME: mlelstv: requires shared libxslt.so in /usr/lib
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/dia/libxslt_filter.*

    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/dia/*.a
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/gnome
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/mime-info
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/pixmaps
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/oaf
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/locale
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

