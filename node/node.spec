##
##  node.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2015 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         node
Summary:      Node JavaScript Server
URL:          http://nodejs.org/
Vendor:       Joyent, Inc.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Web
License:      MIT/BSD
Version:      0.12.1
Release:      20150324

#   list of sources
Source0:      http://nodejs.org/dist/v%{version}/node-v%{version}.tar.gz
Source1:      node.c
Patch0:       node.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101, make, gcc, gcc::with_cxx = yes, python
PreReq:       OpenPKG, openpkg >= 20140101
BuildPreReq:  openssl, libexecinfo, zlib
PreReq:       openssl, libexecinfo, zlib

%description
    Node.js provides an easy way to build scalable network servers in
    JavaScript. It is an event-driven I/O environment based on Google V8
    JavaScript virtual machine version 3.28.73.

%track
    prog node = {
        version   = %{version}
        url       = http://nodejs.org/download/
        regex     = node-v(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n node-v%{version}
    %patch -p0

%build
    #   provide local tool wrapper scripts as we cannot
    #   reliably pass the includes via configure variables
    includes="-I`pwd`/deps/uv/src"
    includes="$includes -I`pwd`/deps/v8"
    includes="$includes -I`pwd`/deps/v8/src"
    includes="$includes -I`pwd`/deps/v8/include"
    includes="$includes -I`pwd`/deps/cares/include"
    mkdir tool
    for tool in gcc g++ c%{l_nil}c c++; do
        ( echo "#!/bin/sh"
          echo "exec %{l_prefix}/bin/$tool $includes \${1+\"\$@\"}"
        ) >tool/$tool
        chmod a+x tool/$tool
    done
    PATH="`pwd`/tool:$PATH"

    #   configure program
    libs="-lexecinfo"
    case "%{l_platform -t} " in
        *-linux* ) libs="$libs -ldl" ;;
    esac
    CC="gcc" \
    CXX="g++" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O} -Wno-deprecated-declarations" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="$libs" \
    %{l_prefix}/bin/python ./configure \
        --prefix=%{l_prefix} \
        --openssl-use-sys \
        --openssl-includes=%{l_prefix}/include \
        --openssl-libpath=%{l_prefix}/lib \
        --shared-zlib \
        --shared-zlib-includes=%{l_prefix}/include \
        --shared-zlib-libpath=%{l_prefix}/lib \
        --without-npm

    #   build program
    %{l_make} %{l_mflags -O}

    #   build wrapper
    %{l_cc} %{l_cflags -O} %{l_cppflags} -DPREFIX="\"%{l_prefix}\"" %{l_ldflags} \
        -o node-wrapper %{SOURCE node.c}

%install
    #   install program
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT

    #   install wrapper
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/node
    mv  $RPM_BUILD_ROOT%{l_prefix}/bin/node \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/node/node
    %{l_shtool} install -c -s -m 755 \
        node-wrapper $RPM_BUILD_ROOT%{l_prefix}/bin/node

    #   post-installation strip-down
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/dtrace
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/systemtap

    #   create NPM package installation areas
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node/usr \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node/pkg

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

