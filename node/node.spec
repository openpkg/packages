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

#   package version
%define       V_node  0.12.0
%define       V_npm   2.5.1

#   package information
Name:         node
Summary:      Node JavaScript Server
URL:          http://nodejs.org/
Vendor:       Joyent, Inc.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      MIT/BSD
Version:      %{V_node}
Release:      20150207

#   list of sources
Source0:      http://nodejs.org/dist/v%{V_node}/node-v%{V_node}.tar.gz
Source1:      https://github.com/npm/npm/archive/v%{V_npm}.tar.gz
Patch0:       node.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, make, gcc, gcc::with_cxx = yes, python
PreReq:       OpenPKG, openpkg >= 20100101
BuildPreReq:  openssl, libexecinfo, zlib
PreReq:       openssl, libexecinfo, zlib

%description
    Node.js provides an easy way to build scalable network servers in
    JavaScript. It is an event-driven I/O environment based on Google V8
    JavaScript virtual machine.

%track
    prog node:node = {
        version   = %{V_node}
        url       = http://nodejs.org/download/
        regex     = node-v(__VER__)\.tar\.gz
    }
    prog node:npm = {
        version   = %{V_npm}
        url       = https://github.com/npm/npm/releases
        regex     = v(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n node-v%{V_node}
    %setup -q -n node-v%{V_node} -T -D -a 1
    rm -rf deps/npm
    mv npm-%{V_npm} deps/npm
    %patch -p0

%build
    #   ensure the right Node executable is used
    %{l_shtool} subst \
        -e 's;/usr/bin/env node;%{l_prefix}/bin/node;g' \
        deps/npm/cli.js \
        deps/npm/bin/npm-cli.js \
        deps/npm/scripts/index-build.js \
        deps/npm/node_modules/semver/bin/semver \
        deps/npm/node_modules/which/bin/which \
        deps/npm/node_modules/nopt/bin/nopt.js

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
        --shared-zlib-libpath=%{l_prefix}/lib

    #   build program
    %{l_make} %{l_mflags -O}

%install
    #   install program
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT

    #   post-installation strip-down
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/dtrace
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/systemtap

    #   provide an unpacked verson of the Node sources
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/share/node/node-gyp
    (   cd $RPM_BUILD_ROOT%{l_prefix}/share/node/node-gyp
        %{l_gzip} -d -c %{SOURCE0} | %{l_tar} xf -
        mv node-v%{version} %{version}
        cd %{version}
        rm -rf deps/npm/node_modules/node-gyp/gyp/test
        find . ! \( -name "*.h" -o -name "*.gypi" \) -type f -print | xargs rm -f >/dev/null 2>&1 || true
        find . -type d -depth -print | xargs rmdir >/dev/null 2>&1 || true
        echo "9" >installVersion
    ) || exit $?

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

