##
##  thrift.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2026 OpenPKG Project <http://openpkg.org/>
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
Name:         thrift
Summary:      Cross-Language Remote Procedure Call Framework
URL:          http://thrift.apache.org/
Vendor:       Facebook
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        RPC
License:      Apache
Version:      0.22.0
Release:      20250726

#   package options
%option       with_java no

#   list of sources
Source0:      http://www.apache.org/dist/thrift/%{version}/thrift-%{version}.tar.gz
Patch0:       thrift.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, gcc::with_cxx = yes, flex, bison
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  boost, libevent, zlib
PreReq:       boost, libevent, zlib
BuildPreReq:  openssl10
PreReq:       openssl10
%if "%{with_java}" == "yes"
BuildPreReq:  java, JAVA-JDK
PreReq:       java, JAVA-JDK
%endif

%description
    Thrift is a software framework for scalable cross-language services
    development. It combines a software stack with a code generation
    engine to build services that work efficiently and seamlessly
    between C++, Java, Python, PHP, Ruby, Erlang, Perl, Haskell, C#,
    Cocoa, JavaScript, Node.js, Smalltalk, and OCaml.

%track
    prog thrift = {
        version   = %{version}
        url       = http://thrift.apache.org/download
        regex     = thrift-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    chmod a+x configure install-sh

%build
    CC="%{l_cc} %{l_cppflags openssl10 . }" \
    CXX="%{l_cxx} %{l_cppflags openssl10 . }" \
    CFLAGS="%{l_cflags -O} %{l_cppflags openssl10 . }" \
    CXXFLAGS="%{l_cxxflags -O} %{l_cppflags openssl10 . }" \
    CPPFLAGS="%{l_cppflags openssl10 . }" \
    LDFLAGS="%{l_ldflags openssl10 . }" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-cpp \
        --with-boost=%{l_prefix} \
        --with-libevent=%{l_prefix} \
        --with-zlib=%{l_prefix} \
%if "%{with_java}" == "yes"
        --with-java \
%else
        --without-java \
%endif
        --without-qt4 \
        --without-nodejs \
        --without-lua \
        --without-c_glib \
        --without-csharp \
        --without-erlang \
        --without-python \
        --without-perl \
        --without-php \
        --without-php_extension \
        --without-ruby \
        --without-rs \
        --without-go \
        --without-d \
        --without-haskell \
        --disable-shared \
        --disable-tests \
        --disable-tutorial \
        --disable-nls
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/charset.alias
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

