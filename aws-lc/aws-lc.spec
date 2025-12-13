##
##  aws-lc.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2025 OpenPKG Project <http://openpkg.org/>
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
Name:         aws-lc
Summary:      AWS LibCrypto
URL:          https://github.com/aws/aws-lc
Vendor:       Amazon
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Cryptography
License:      OpenSSL/Apache
Version:      1.66.0
Release:      20251213

#   list of sources
Source0:      https://github.com/aws/aws-lc/archive/refs/tags/v%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc13, gcc13::with_cxx = yes, cmake, make
PreReq:       OpenPKG, openpkg >= 20160101

%description
    AWS-LC is a general-purpose cryptographic library maintained by the
    AWS Cryptography team for AWS and their customers. It іs based on
    code from the Google BoringSSL project and the OpenSSL project.
    AWS-LC contains portable C implementations of algorithms needed for
    TLS and common applications. For performance critical algorithms,
    optimized assembly versions are included for x86 and ARM.

%track
    prog aws-lc = {
        version   = %{version}
        url       = https://github.com/aws/aws-lc/releases
        regex     = tree/v(\d+\.\d+\.\d+)
    }

%prep
    %setup -q

%build
    mkdir build
    cd build
    cmake \
        -Wno-dev \
        -DCMAKE_BUILD_TYPE="Release" \
        -DCMAKE_INSTALL_PREFIX="%{l_prefix}" \
        -DCMAKE_C_COMPILER="gcc13" \
        -DCMAKE_C_FLAGS="%{l_cflags} %{l_cppflags}" \
        -DCMAKE_CXX_COMPILER="g++13" \
        -DCMAKE_CXX_FLAGS="%{l_cxxflags} %{l_cppflags}" \
        -DCMAKE_EXE_LINKER_FLAGS="%{l_ldflags}" \
        -DBUILD_TESTING=OFF \
        -DDISABLE_PERL=ON \
        -DDISABLE_GO=ON \
        ..
    %{l_make} %{l_mflags -O}

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/aws-lc \
        $RPM_BUILD_ROOT%{l_prefix}/include/aws-lc/openssl \
        $RPM_BUILD_ROOT%{l_prefix}/lib/aws-lc/pkgconfig
    %{l_shtool} install -c -s -m 775 \
        build/tool/bssl $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        build/crypto/libcrypto.a $RPM_BUILD_ROOT%{l_prefix}/lib/aws-lc/
    %{l_shtool} install -c -m 644 \
        build/ssl/libssl.a $RPM_BUILD_ROOT%{l_prefix}/lib/aws-lc/
    %{l_shtool} install -c -m 644 \
        include/openssl/*.h \
        $RPM_BUILD_ROOT%{l_prefix}/include/aws-lc/openssl/
    %{l_shtool} install -c -m 644 \
        build/pkgconfig/*.pc $RPM_BUILD_ROOT%{l_prefix}/lib/aws-lc/pkgconfig/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

