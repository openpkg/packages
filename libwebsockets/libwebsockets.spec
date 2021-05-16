##
##  libwebsockets.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2021 OpenPKG Project <http://openpkg.org/>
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
Name:         libwebsockets
Summary:      WebSockets Library
URL:          http://libwebsockets.org/
Vendor:       Andy Green
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      LGPL
Version:      4.2.0
Release:      20210516

#   list of sources
Source0:      https://github.com/warmcat/libwebsockets/archive/v%{version}.tar.gz
Patch0:       libwebsockets.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, cmake, gcc
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  openssl, zlib
PreReq:       openssl, zlib

%description
    Libwebsockets is a lightweight C library to support the WebSockets
    network protocol.

%track
    prog libwebsockets = {
        version   = %{version}
        url       = https://github.com/warmcat/libwebsockets/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    #   configure program
    DESTDIR=$RPM_BUILD_ROOT%{l_prefix} \
    cmake \
        -DCMAKE_BUILD_TYPE="Release" \
        -DCMAKE_INSTALL_PREFIX="%{l_prefix}" \
        -DCMAKE_C_COMPILER="%{l_cc}" \
        -DCMAKE_C_FLAGS="%{l_cflags} %{l_cppflags}" \
        -DCMAKE_EXE_LINKER_FLAGS="%{l_ldflags}" \
        -DLWS_WITH_SHARED=OFF \
        -DLWS_WITH_STATIC=ON \
        -DLWS_WITH_SSL=ON \
        -DLWS_OPENSSL_LIBRARIES="%{l_prefix}/lib/libssl.a;%{l_prefix}/lib/libcrypto.a" \
        -DLWS_OPENSSL_INCLUDE_DIRS=%{l_prefix}/include \
        -DLWS_WITH_ZLIB=ON \
        -DLWS_ZLIB_LIBRARIES="%{l_prefix}/lib/libz.a" \
        -DLWS_ZLIB_INCLUDE_DIRS=%{l_prefix}/include \
        -DLWS_WITH_HTTP2=ON \
        -DLWS_WITH_LIBEV=OFF \
        -DLWS_WITH_LIBUV=OFF \
        -DLWS_WITHOUT_TESTAPPS=ON \
        -DLWS_WITH_EXTERNAL_POLL=ON \
        -DDISABLE_WERROR=ON \
        .

    #   build program
    %{l_make} %{l_mflags}

%install
    #   install program
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

