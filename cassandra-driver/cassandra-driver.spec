##
##  cassandra-driver.spec -- OpenPKG RPM Package Specification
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
Name:         cassandra-driver
Summary:      Cassandra C/C++ Client Driver
URL:          https://github.com/datastax/cpp-driver
Vendor:       DataStax
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      Apache
Version:      2.3.0
Release:      20160513

#   list of sources
Source0:      https://github.com/datastax/cpp-driver/archive/%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, pkgconfig, gcc, gcc::with_cxx = yes, cmake
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  openssl, libuv
PreReq:       openssl, libuv

%description
    This is a modern, feature-rich, and highly tunable C/C++ client
    library for Apache Cassandra, using exclusively Cassandra's native
    protocol and Cassandra Query Language v3.

%track
    prog cassandra-dirver = {
        version   = %{version}
        url       = https://github.com/datastax/cpp-driver/releases
        regex     = v(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n cpp-driver-%{version}

%build
    mkdir build
    cd build
    cmake \
        -DCMAKE_BUILD_TYPE="Release" \
        -DCMAKE_INSTALL_PREFIX="%{l_prefix}" \
        -DCMAKE_C_COMPILER="%{l_cc}" \
        -DCMAKE_C_FLAGS="%{l_cflags} %{l_cppflags}" \
        -DCMAKE_EXE_LINKER_FLAGS="%{l_ldflags}" \
        -DCMAKE_CXX_COMPILER="%{l_cxx}" \
        -DCASS_BUILD_SHARED=OFF \
        -DCASS_BUILD_STATIC=ON \
        -DCASS_INSTALL_HEADER=ON \
        -DCASS_INSTALL_PKG_CONFIG=ON \
        -DCASS_USE_OPENSSL=ON \
        ..
    %{l_make} %{l_mflags}

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig \
        $RPM_BUILD_ROOT%{l_prefix}/include
    %{l_shtool} install -c -m 644 \
        build/libcassandra_static.a \
        $RPM_BUILD_ROOT%{l_prefix}/lib/libcassandra.a
    %{l_shtool} install -c -m 644 \
        build/cassandra_static.pc \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig/cassandra.pc
    %{l_shtool} install -c -m 644 \
        include/*.h \
        $RPM_BUILD_ROOT%{l_prefix}/include/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

