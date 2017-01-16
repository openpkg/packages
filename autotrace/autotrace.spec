##
##  autotrace.spec -- OpenPKG RPM Package Specification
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
Name:         autotrace
Summary:      Bitmap to Vector Graphics Conversion
URL:          http://autotrace.sf.net/
Vendor:       Martin Weber
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Graphics
License:      GPL
Version:      0.31.1
Release:      20170116

#   list of sources
Source0:      http://download.sourceforge.net/autotrace/autotrace-%{version}.tar.gz
Patch0:       autotrace.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, pstoedit
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  imagemagick, zlib, png
PreReq:       imagemagick, zlib, png

%description
    AutoTrace is a program for converting bitmap to vector graphics.
    The aim of the AutoTrace project is the development of a freely
    available application with a functionality similar to CorelTrace or
    Adobe Streamline.

%track
    prog autotrace = {
        version   = %{version}
        url       = http://sourceforge.net/projects/autotrace/files/AutoTrace/
        regex     = autotrace-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    %{l_shtool} subst \
        -e 's|Magick-config|MagickWand-config|g' \
        -e '/$PSTOEDIT_CONFIG/s|--version|--modversion|' \
        -e 's|$PSTOEDIT_CONFIG $pstoedit_args|pkg-config pstoedit|' \
        -e '/^PSTOEDIT_CONFIG=/s|=.*$|=pkg-config|' \
        configure
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags ImageMagick-7 .}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-magick \
        --with-pstoedit \
        --with-pstoedit-prefix=%{l_prefix} \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/*.la
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std}

%files -f files

%clean

