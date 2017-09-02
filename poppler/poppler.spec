##
##  poppler.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         poppler
Summary:      PDF Rendering Library
URL:          http://poppler.freedesktop.org/
Vendor:       Derek Noonburg, Kristian Hagsberg
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Postscript
License:      GPL
Version:      0.58.0
Release:      20170902

#   list of sources
Source0:      http://poppler.freedesktop.org/poppler-%{version}.tar.xz
Patch0:       poppler.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20160101, poppler-data
BuildPreReq:  zlib, png, jpeg, tiff, openjpeg, cairo, freetype, fontconfig, lcms, curl, glib
PreReq:       zlib, png, jpeg, tiff, openjpeg, cairo, freetype, fontconfig, lcms, curl, glib

%description
    Poppler is a fork of the PDF viewer XPDF code base, developed by
    Derek Noonburg of Glyph and Cog, LLC. The purpose is to provide PDF
    rendering functionality as a library.

%track
    prog poppler = {
        version   = %{version}
        url       = http://poppler.freedesktop.org/
        regex     = poppler-(__VER__)\.tar\.(gz|xz)
    }

%prep
    %setup -q
    %patch -p0

%build
    %{l_shtool} subst -e 's;-Wall;;' configure
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O} -Wno-write-strings" \
    CXXFLAGS="%{l_cxxflags -O} -Wno-write-strings" \
    CPPFLAGS="%{l_cppflags tiff .}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-ljpeg -lz -lm" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --enable-zlib \
        --enable-libcurl \
        --enable-libpng \
        --enable-libjpeg \
        --enable-libopenjpeg=openjpeg2 \
        --enable-libtiff \
        --enable-splash-output \
        --enable-cairo-output \
        --enable-poppler-glib \
        --enable-xpdf-headers \
        --disable-gtk-doc \
        --disable-poppler-qt4 \
        --disable-nss \
        --enable-cms \
        --enable-utils \
        --enable-compile-warnings=no \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/gtk-doc >/dev/null 2>&1 || true
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/include/poppler \
        $RPM_BUILD_ROOT%{l_prefix}/include/poppler/splash \
        $RPM_BUILD_ROOT%{l_prefix}/include/poppler/goo
    %{l_shtool} install -c -m 644 \
        poppler/*.h $RPM_BUILD_ROOT%{l_prefix}/include/poppler/
    %{l_shtool} install -c -m 644 \
        splash/*.h $RPM_BUILD_ROOT%{l_prefix}/include/poppler/splash/
    %{l_shtool} install -c -m 644 \
        goo/*.h $RPM_BUILD_ROOT%{l_prefix}/include/poppler/goo/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

