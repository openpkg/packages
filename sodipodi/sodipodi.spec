##
##  sodipodi.spec -- OpenPKG RPM Specification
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

#   package information
Name:         sodipodi
Summary:      Vector Drawing Application
URL:          http://www.sodipodi.com/
Vendor:       Lauris Kaplinski
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Graphics
License:      GPL
Version:      0.34
Release:      20041222

#   list of sources
Source0:      ftp://ftp.sourceforge.net/pub/sourceforge/s/so/sodipodi/sodipodi-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gtk2, xft, gettext, libart, libxml, libiconv, freetype, zlib
PreReq:       OpenPKG, openpkg >= 20040130, gtk2, xft, gettext, libart, libxml, libiconv, freetype, zlib
AutoReq:      no
AutoReqProv:  no

%description
    Sodipodi is a general purpose vector drawing application similar to
    Sketch or Adobe Illustrator. Using a subset of W3C SVG as its native
    file format, sodipodi provides fine antialiased displays by employing an
    advanced imaging engine supporting alpha transparency and vector fonts
    as well.

%track
    prog sodipodi = {
        version   = %{version}
        url       = ftp://ftp.sourceforge.net/pub/sourceforge/s/so/sodipodi/
        regex     = sodipodi-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e 's;\(#include \)<malloc.h>;\1<stdlib.h>;' \
        src/helper/action.c \
        src/helper/bezier-utils.c \
        src/libarikkei/arikkei-dict.c \
        src/libarikkei/arikkei-strlib.c \
        src/libarikkei/arikkei-token.c \
        src/libnr/nr-pathops.c \
        src/xml/repr-io.c
    %{l_shtool} subst \
        -e 's;\(XFT_CFLAGS=`$PKG_CONFIG --cflags "\)fontconfig\("`\);\1xft\2;' \
        -e 's;\(XFT_LIBS=`$PKG_CONFIG --libs "\)fontconfig\("`\);\1xft\2;' \
        -e 's;\(XFT_PKG_ERRORS=`$PKG_CONFIG --errors-to-stdout --print-errors "\)fontconfig\("`\);\1xft\2;' \
        configure
    %{l_shtool} subst \
        -e 's;#ifdef __FreeBSD__;#if defined(__FreeBSD__) \&\& defined(__i386__);' \
        src/main.c

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    USE_NLS=no \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-shared \
        --with-xft=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/applications
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/locale
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

