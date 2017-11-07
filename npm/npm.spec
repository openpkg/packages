##
##  npm.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_npm     5.5.1
%define       V_node9   9.0.0
%define       V_node8   8.9.0
%define       V_node6   6.12.0
%define       V_node4   4.8.6
%define       V_node0   0.12.18

#   package information
Name:         npm
Summary:      Node Package Manager
URL:          https://www.npmjs.com/
Vendor:       npm, Inc.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Archiver
License:      MIT
Version:      %{V_npm}
Release:      20171107

#   list of sources
Source0:      https://github.com/npm/npm/archive/v%{V_npm}.tar.gz
Source1:      http://nodejs.org/download/release/v%{V_node9}/node-v%{V_node9}-headers.tar.gz
Source2:      http://nodejs.org/download/release/v%{V_node8}/node-v%{V_node8}-headers.tar.gz
Source3:      http://nodejs.org/download/release/v%{V_node6}/node-v%{V_node6}-headers.tar.gz
Source4:      http://nodejs.org/download/release/v%{V_node4}/node-v%{V_node4}-headers.tar.gz
Source5:      http://nodejs.org/download/release/v%{V_node0}/node-v%{V_node0}-headers.tar.gz
Patch0:       npm.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, node, python

%description
    NPM is the package manager for Node.js.

%track
    prog npm:npm = {
        version   = %{V_npm}
        url       = https://github.com/npm/npm/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog npm:node9 = {
        version   = %{V_node9}
        url       = https://nodejs.org/download/release/
        regex     = v(\d+\.\d+\.\d+)
    }
    prog npm:node8 = {
        version   = %{V_node8}
        url       = https://nodejs.org/download/release/
        regex     = v(8\.\d+\.\d+)
    }
    prog npm:node6 = {
        version   = %{V_node6}
        url       = https://nodejs.org/download/release/
        regex     = v(6\.\d+\.\d+)
    }
    prog npm:node4 = {
        version   = %{V_node4}
        url       = https://nodejs.org/download/release/
        regex     = v(4\.\d+\.\d+)
    }
    prog npm:node0 = {
        version   = %{V_node0}
        url       = https://nodejs.org/download/release/
        regex     = v(0\.\d+\.\d+)
    }

%prep
    %setup -q
    %patch -p0

%build
    #   configure NPM
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    %{l_bash} ./configure \
        --prefix=%{l_prefix} \
        --disable-shared \
        --disable-nls

    #   ensure the right Node executable is used
    %{l_shtool} subst \
        -e 's;/usr/bin/env node;%{l_prefix}/bin/node;g' \
        bin/npm-cli.js \
        bin/npx-cli.js \
        scripts/index-build.js \
        node_modules/semver/bin/semver \
        node_modules/which/bin/which \
        node_modules/nopt/bin/nopt.js

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node/pkg/npm \
        $RPM_BUILD_ROOT%{l_prefix}/share/npm/node-gyp

    #   install startup wrapper
    (   echo "#!/bin/sh"
        echo "exec %{l_prefix}/bin/node \\%{l_nil}"
        echo "    --max-old-space-size=4096 \\%{l_nil}"
        echo "    %{l_prefix}/lib/node/pkg/npm/bin/npm-cli.js \\%{l_nil}"
        echo "    \${1+\"\$@\"}"
    ) >npm.sh
    %{l_shtool} install -c -m 755 \
        npm.sh $RPM_BUILD_ROOT%{l_prefix}/bin/npm
    (   echo "#!/bin/sh"
        echo "exec %{l_prefix}/bin/node \\%{l_nil}"
        echo "    --max-old-space-size=4096 \\%{l_nil}"
        echo "    %{l_prefix}/lib/node/pkg/npm/bin/npx-cli.js \\%{l_nil}"
        echo "    \${1+\"\$@\"}"
    ) >npx.sh
    %{l_shtool} install -c -m 755 \
        npx.sh $RPM_BUILD_ROOT%{l_prefix}/bin/npx

    #   install node-gyp wrapper
    (   echo "#!/bin/sh"
        echo "NODE_GYP=\"%{l_prefix}/share/npm/node-gyp\""
        echo "export NODE_GYP"
        echo "exec %{l_prefix}/bin/node \\%{l_nil}"
        echo "    --max-old-space-size=4096 \\%{l_nil}"
        echo "    %{l_prefix}/lib/node/pkg/npm/node_modules/node-gyp/bin/node-gyp.js \\%{l_nil}"
        echo "    \${1+\"\$@\"}"
    ) >npm-node-gyp.sh
    %{l_shtool} install -c -m 755 \
        npm-node-gyp.sh $RPM_BUILD_ROOT%{l_prefix}/bin/npm-node-gyp

    #   install NPM sources
    rm -f bin/npm.cmd bin/npm
    rm -rf test
    rm -rf doc
    rm -rf html
    rm -f AUTHORS CHANGELOG.md CONTRIBUTING.md LICENSE README.md
    rm -f node_modules/columnify/node_modules/.bin/strip-ansi
    rm -f node_modules/request/node_modules/har-validator/node_modules/chalk/node_modules/.bin/strip-ansi
    cp -rp * \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node/pkg/npm/

    #   provide an unpacked verson of the Node sources
    (   cd $RPM_BUILD_ROOT%{l_prefix}/share/npm/node-gyp
        %{l_gzip} -d -c %{SOURCE1} | %{l_tar} xf -
        mv node-v%{V_node9} %{V_node9}
        echo "9" >%{V_node9}/installVersion
        %{l_gzip} -d -c %{SOURCE2} | %{l_tar} xf -
        mv node-v%{V_node8} %{V_node8}
        echo "9" >%{V_node8}/installVersion
        %{l_gzip} -d -c %{SOURCE3} | %{l_tar} xf -
        mv node-v%{V_node6} %{V_node6}
        echo "9" >%{V_node6}/installVersion
        %{l_gzip} -d -c %{SOURCE4} | %{l_tar} xf -
        mv node-v%{V_node4} %{V_node4}
        echo "9" >%{V_node4}/installVersion
        %{l_gzip} -d -c %{SOURCE5} | %{l_tar} xf -
        mv node-v%{V_node0} %{V_node0}
        echo "9" >%{V_node0}/installVersion
    ) || exit $?

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

