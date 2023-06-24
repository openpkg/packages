##
##  leptonica.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2023 OpenPKG Project <http://openpkg.org/>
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
Name:         leptonica
Summary:      Image Processing Library
URL:          http://leptonica.com/
Vendor:       Dan Bloomberg
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Graphics
License:      MIT
Version:      1.83.1
Release:      20230624

#   list of sources
Source0:      https://github.com/DanBloomberg/leptonica/releases/download/%{version}/leptonica-%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  zlib, png, jpeg, tiff
PreReq:       zlib, png, jpeg, tiff

%description
    Leptonica is an image processing and image analysis library
    featuring: Rasterop (a.k.a. bitblt); Affine transformations
    (scaling, translation, rotation, shear) on images of arbitrary pixel
    depth; Binary and grayscale morphology, rank order, and convolution;
    Seedfill and connected components; Image transformations combining
    changes in scale and pixel depth; and Pixelwise masking, blending,
    enhancement, arithmetic ops, etc.

%track
    prog leptonica = {
        version   = %{version}
        url       = https://github.com/DanBloomberg/leptonica/releases
        regex     = tree/(\d+\.\d+\.\d+)
    }

%prep
    %setup -q

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags tiff .}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --without-giflib \
        --without-libwebp \
        --without-libopenjpeg \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    for prg in $RPM_BUILD_ROOT%{l_prefix}/bin/*; do
        mv $prg `echo $prg | sed -e 's;\(.*/\)\([^/]*\)$;\1lept-\2;'`
    done
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

