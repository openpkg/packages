##
##  mesos.spec -- OpenPKG RPM Package Specification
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
Name:         mesos
Summary:      Mesos Cluster Manager
URL:          http://mesos.apache.org/
Vendor:       Apache Software Foundation
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      Apache
Version:      1.8.0
Release:      20190510

#   list of sources
Source0:      http://archive.apache.org/dist/mesos/%{version}/mesos-%{version}.tar.gz
Patch0:       mesos.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  leveldb, zlib, openssl, libexecinfo, curl, sasl, subversion-libs, apr, libevent, gflags, leveldb, protobuf
PreReq:       leveldb, zlib, openssl, libexecinfo, curl, sasl, subversion-libs, apr, libevent, gflags, leveldb, protobuf

%description
    Apache Mesos is a cluster manager, originally developed at the
    University of California, Berkeley. The Mesos kernel runs on every
    machine and provides applications with APIs for resource management
    and scheduling across entire datacenter and cloud environments.

%track
    prog mesos = {
        version   = %{version}
        url       = http://mesos.apache.org/downloads/
        regex     = dist/mesos/(\d+\.\d+\.\d+)
    }

%prep
    %setup -q
    %patch -p0

%build
    %{l_shtool} subst \
        -e "s;apr-1;apr;g" \
        configure \
        3rdparty/libprocess/configure
    CC="%{l_cc} -pthread" \
    CXX="%{l_cxx} -pthread" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags apr subversion .}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lssl -lcrypto -lsnappy `curl-config --libs`" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-java \
        --disable-python \
        --enable-ssl \
        --enable-libevent \
        --with-leveldb=%{l_prefix} \
        --with-protobuf=%{l_prefix} \
        --enable-shared \
        --enable-static \
        --disable-nls
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

