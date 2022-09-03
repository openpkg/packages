##
##  libvips.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2022 OpenPKG Project <http://openpkg.org/>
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
Name:         libvips
Summary:      Image Processing Library
URL:          https://libvips.github.io/libvips/
Vendor:       Nicos Dessipris, Kirk Martinez, John Cupitt et al.
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Graphics
License:      LGPL
Version:      8.13.1
Release:      20220903

#   package options
%option       with_svg  yes

#   list of sources
Source0:      https://github.com/libvips/libvips/releases/download/v%{version}/vips-%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  lcms, png, zlib, jpeg
PreReq:       lcms, png, zlib, jpeg
%if "%{with_svg}" == "yes"
BuildPreReq:  librsvg
PreReq:       librsvg
%endif

%description
    libvips is a demand-driven, horizontally threaded image processing
    library. Compared to similar libraries, libvips runs quickly
    and uses little memory. It has around 300 operations covering
    arithmetic, histograms, convolution, morphological operations,
    frequency filtering, colour, resampling, statistics and others.

%track
    prog libvips = {
        version   = %{version}
        url       = https://github.com/libvips/libvips/releases
        regex     = vips-(\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -n vips-%{version}

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
%if "%{with_svg}" == "yes"
    LIBS="`pkg-config librsvg-2.0 --libs`" \
%endif
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --with-zlib \
        --with-zlib-includes=%{l_prefix}/include \
        --with-zlib-libraries=%{l_prefix}/lib \
        --with-png \
        --with-png-includes=%{l_prefix}/include \
        --with-png-libraries=%{l_prefix}/lib \
        --with-jpeg \
        --with-jpeg-includes=%{l_prefix}/include \
        --with-jpeg-libraries=%{l_prefix}/lib \
        --with-lcms \
        --without-poppler \
        --without-magick \
        --without-gsf \
        --without-fftw \
%if "%{with_svg}" == "yes"
        --with-rsvg \
%else
        --without-rsvg \
%endif
        --without-tiff \
        --without-giflib \
        --without-orc \
        --without-pangoft2 \
        --without-x \
        --disable-gtk-doc \
        --disable-gtk-doc-html \
        --disable-gtk-doc-pdf \
        --disable-shared \
        --disable-nls
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/locale
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/gtk-doc
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

