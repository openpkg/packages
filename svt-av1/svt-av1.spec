##
##  svt-av1.spec -- OpenPKG RPM Package Specification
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
Name:         svt-av1
Summary:      AV1 Encoder/Decoder Library
URL:          https://gitlab.com/AOMediaCodec/SVT-AV1
Vendor:       Netflix & Alliance for Open Media
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Multimedia
License:      BSD
Version:      1.5.0
Release:      20230509

#   list of sources
Source0:      https://gitlab.com/AOMediaCodec/SVT-AV1/-/archive/v%{version}/SVT-AV1-v%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, gcc::with_cxx = yes, cmake, make, nasm
PreReq:       OpenPKG, openpkg >= 20160101

%description
    The Scalable Video Technology for AV1 (SVT-AV1 Encoder and
    Decoder) is an AV1-compliant software encoder/decoder library.
    The work on the SVT-AV1 encoder targets the development of a
    production-quality AV1-encoder with performance levels applicable to
    a wide range of applications, from premium VOD to real-time and live
    encoding/transcoding. The SVT-AV1 decoder implementation targets
    future codec research activities.

%track
    prog svt-av1 = {
        version   = %{version}
        url       = https://gitlab.com/AOMediaCodec/SVT-AV1/-/tags
        regex     = tags/(__VER__)
    }

%prep
    %setup -q -n SVT-AV1-v%{version}

%build
    mkdir build
    cd build
    cmake \
        -Wno-dev \
        -DCMAKE_BUILD_TYPE="Release" \
        -DCMAKE_INSTALL_PREFIX=$RPM_BUILD_ROOT%{l_prefix} \
        -DCMAKE_C_COMPILER="%{l_cc}" \
        -DCMAKE_C_FLAGS="%{l_cflags} %{l_cppflags}" \
        -DCMAKE_EXE_LINKER_FLAGS="%{l_ldflags}" \
        -DCMAKE_CXX_COMPILER="%{l_cxx}" \
        -DBUILD_SHARED_LIBS=OFF \
        -DBUILD_TESTING=OFF \
        -DEXCLUDE_HASH=ON \
        ..
    %{l_make} %{l_mflags -O}

%install
    (   cd build
        cmake -DCMAKE_INSTALL_PREFIX=$RPM_BUILD_ROOT%{l_prefix} -P cmake_install.cmake
        %{l_shtool} subst \
            -e 's;^prefix=.*;prefix=%{l_prefix};g' \
            $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig/*.pc
    ) || exit $?
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

