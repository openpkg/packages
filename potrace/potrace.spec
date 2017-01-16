##
##  potrace.spec -- OpenPKG RPM Package Specification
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
Name:         potrace
Summary:      Bitmap to Vector Tracing Utility
URL:          http://potrace.sourceforge.net/
Vendor:       Peter Selinger
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Graphics
License:      GPL
Version:      1.13
Release:      20170116

#   list of sources
Source0:      http://potrace.sourceforge.net/download/%{version}/potrace-%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  zlib
PreReq:       zlib

%description
    Potrace(TM) is a tool for tracing a bitmap, which means,
    transforming a bitmap into a smooth, scalable image. The input is
    a bitmap (PBM, PGM, PPM, or BMP format), and the default output is
    an encapsulated PostScript file (EPS). A typical use is to create
    EPS files from scanned data, such as company or university logos,
    handwritten notes, etc. The resulting image is not "jaggy" like
    a bitmap, but smooth. It can then be rendered at any resolution.
    Potrace can currently produce the following output formats: EPS,
    PostScript, PDF, SVG (scalable vector graphics), DXF, GeoJSON, PGM
    (for easy antialiasing of pixel-based images), Gimppath, and XFig.
    Additional backends might be added in the future. Mkbitmap is a
    program distributed with Potrace which can be used to pre-process
    the input for better tracing behavior on greyscale and color images.

%track
    prog potrace = {
        version   = %{version}
        url       = http://potrace.sourceforge.net/
        regex     = potrace-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --enable-zlib \
        --enable-metric \
        --enable-a4 \
        --with-libpotrace \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

