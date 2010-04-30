##
##  fontforge.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2010 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_snapshot  20100430
%define       V_release   20100429
%define       V_freetype  2.3.12

#   package information
Name:         fontforge
Summary:      Font Editor
URL:          http://fontforge.sourceforge.net/
Vendor:       Francois Pinard
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Typesetting
License:      GPL
Version:      %{V_snapshot}
Release:      20100430

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/fontforge/fontforge-%{V_snapshot}.tar.gz
Source1:      http://download.savannah.gnu.org/releases/freetype/freetype-%{V_freetype}.tar.gz
Source2:      fontconvert.sh
Patch0:       fontforge.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, config
PreReq:       OpenPKG, openpkg >= 20100101
BuildPreReq:  jpeg, tiff, giflib, png12, zlib, libiconv, freetype
PreReq:       jpeg, tiff, giflib, png12, zlib, libiconv, freetype

%description
    An outline font editor that lets you create your own postscript,
    truetype, opentype, cid-keyed, multi-master, cff, svg and bitmap
    (bdf, FON, NFNT) fonts, or edit existing ones. Also lets you convert
    one format to another. FontForge has support for many Macintosh font
    formats, too.

%track
    prog fontforge:fontforge-snapshot = {
        version   = %{V_snapshot}
        url       = http://download.openpkg.org/components/versioned/fontforge/
        regex     = fontforge-(__VER__)\.tar\.gz
    }
    prog fontforge:fontforge-release = {
        version   = %{V_release}
        url       = http://sourceforge.net/projects/fontforge/files/
        regex     = fontforge_full-(__VER__)\.tar\.bz2
    }
    prog fontforge:freetype = {
        version   = %{V_freetype}
        url       = http://savannah.nongnu.org/download/freetype/
        regex     = freetype-(\d+\.\d+(\.\d+)?)\.tar\.gz
    }

%prep
    %setup -q -n fontforge
    %setup -q -n fontforge -T -D -a 1
    %patch -p0
    find . -name CVS -type d -print | xargs rm -rf

%build
    %{l_shtool} subst \
        -e 's;/usr/local;%{l_prefix};g' \
        -e 's;/usr/pkg;%{l_prefix};g' \
        -e 's;/usr/X11R6;%{l_prefix};g' \
        -e 's;-O2;;' \
        configure
    ( echo "ac_cv_lib_png_png_create_read_struct=no"
      echo "ac_cv_lib_pthread_pthread_create=no"
      echo "ac_cv_header_pthread_h=no"
    ) >config.cache
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags} %{l_cppflags tiff libpng12 .}" \
    CPPFLAGS="%{l_cppflags tiff libpng12 .}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-ljpeg -lz -lm -liconv" \
    ./configure \
        --cache-file=./config.cache \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --with-freetype-src=`pwd`/freetype-%{V_freetype} \
        --without-freetype-bytecode \
        --with-static-imagelibs \
        --enable-devicetables \
        --enable-gb12345 \
        --enable-type3 \
        --enable-double \
        --without-cairo \
        --without-pango \
        --without-x \
        --without-python \
        --without-iconv \
        --disable-pyextension \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share >/dev/null 2>&1 || true
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE fontconvert.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/fontconvert
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

