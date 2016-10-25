##
##  npm2.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2016 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_npm     2.15.11
%define       V_node7   7.0.0
%define       V_node6   6.9.1
%define       V_node5   5.12.0
%define       V_node4   4.6.1
%define       V_node0   0.12.17

#   package information
Name:         npm2
Summary:      Node Package Manager (V2)
URL:          https://www.npmjs.com/
Vendor:       npm, Inc.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Archiver
License:      MIT
Version:      %{V_npm}
Release:      20161025

#   list of sources
Source0:      https://github.com/npm/npm/archive/v%{V_npm}.tar.gz
Source1:      http://nodejs.org/download/release/v%{V_node7}/node-v%{V_node7}-headers.tar.gz
Source2:      http://nodejs.org/download/release/v%{V_node6}/node-v%{V_node6}-headers.tar.gz
Source3:      http://nodejs.org/download/release/v%{V_node5}/node-v%{V_node5}-headers.tar.gz
Source4:      http://nodejs.org/download/release/v%{V_node4}/node-v%{V_node4}-headers.tar.gz
Source5:      http://nodejs.org/download/release/v%{V_node0}/node-v%{V_node0}-headers.tar.gz
Patch0:       npm2.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, node, python

%description
    NPM is the package manager for Node.js.

%track
    prog npm2:npm = {
        version   = %{V_npm}
        url       = https://github.com/npm/npm/releases
        regex     = v(2\.\d+\.\d+)\.tar\.gz
    }
    prog npm2:node7 = {
        version   = %{V_node7}
        url       = https://nodejs.org/download/release/
        regex     = v(\d+\.\d+\.\d+)
    }
    prog npm2:node6 = {
        version   = %{V_node6}
        url       = https://nodejs.org/download/release/
        regex     = v(6\.\d+\.\d+)
    }
    prog npm2:node5 = {
        version   = %{V_node5}
        url       = https://nodejs.org/download/release/
        regex     = v(5\.\d+\.\d+)
    }
    prog npm2:node4 = {
        version   = %{V_node4}
        url       = https://nodejs.org/download/release/
        regex     = v(4\.\d+\.\d+)
    }
    prog npm2:node0 = {
        version   = %{V_node0}
        url       = https://nodejs.org/download/release/
        regex     = v(0\.\d+\.\d+)
    }

%prep
    %setup -q -n npm-%{V_npm}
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
        cli.js \
        bin/npm-cli.js \
        scripts/index-build.js \
        node_modules/semver/bin/semver \
        node_modules/which/bin/which \
        node_modules/nopt/bin/nopt.js

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node/pkg/npm2 \
        $RPM_BUILD_ROOT%{l_prefix}/share/npm2/node-gyp

    #   install startup wrapper
    (   echo "#!/bin/sh"
        echo "exec %{l_prefix}/bin/node \\%{l_nil}"
        echo "    --max-old-space-size=4096 \\%{l_nil}"
        echo "    %{l_prefix}/lib/node/pkg/npm2/bin/npm-cli.js \\%{l_nil}"
        echo "    \${1+\"\$@\"}"
    ) >npm2.sh
    %{l_shtool} install -c -m 755 \
        npm2.sh $RPM_BUILD_ROOT%{l_prefix}/bin/npm2

    #   install node-gyp wrapper
    (   echo "#!/bin/sh"
        echo "NODE_GYP=\"%{l_prefix}/share/npm2/node-gyp\""
        echo "export NODE_GYP"
        echo "exec %{l_prefix}/bin/node \\%{l_nil}"
        echo "    --max-old-space-size=4096 \\%{l_nil}"
        echo "    %{l_prefix}/lib/node/pkg/npm2/node_modules/node-gyp/bin/node-gyp.js \\%{l_nil}"
        echo "    \${1+\"\$@\"}"
    ) >npm2-node-gyp.sh
    %{l_shtool} install -c -m 755 \
        npm2-node-gyp.sh $RPM_BUILD_ROOT%{l_prefix}/bin/npm2-node-gyp

    #   install NPM sources
    rm -f bin/npm.cmd bin/npm
    rm -rf test
    rm -rf doc
    rm -rf html
    find . -name test -type d -print | xargs rm -rf
    find . -name example -type d -print | xargs rm -rf
    find . -name examples -type d -print | xargs rm -rf
    find . -name ChangeLog -type f -print | xargs rm -f
    find . -name CHANGELOG.md -type f -print | xargs rm -f
    find . -name README.md -type f -print | xargs rm -f
    find . -name README.markdown -type f -print | xargs rm -f
    find . -name Readme.md -type f -print | xargs rm -f
    find . -name .npmignore -type f -print | xargs rm -f
    find . -name .travis.yml -type f -print | xargs rm -f
    find . -name LICENSE -type f -print | xargs rm -f
    find . -name LICENSE.txt -type f -print | xargs rm -f
    find . -name LICENCE -type f -print | xargs rm -f
    find . -name License -type f -print | xargs rm -f
    find . -name AUTHORS -type f -print | xargs rm -f
    find . -name CONTRIBUTING.md -type f -print | xargs rm -f
    rm -f node_modules/columnify/node_modules/.bin/strip-ansi
    rm -f node_modules/request/node_modules/har-validator/node_modules/chalk/node_modules/.bin/strip-ansi
    cp -rp * \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node/pkg/npm2/

    #   provide an unpacked verson of the Node sources
    (   cd $RPM_BUILD_ROOT%{l_prefix}/share/npm2/node-gyp
        %{l_gzip} -d -c %{SOURCE1} | %{l_tar} xf -
        mv node-v%{V_node7} %{V_node7}
        echo "9" >%{V_node7}/installVersion
        %{l_gzip} -d -c %{SOURCE2} | %{l_tar} xf -
        mv node-v%{V_node6} %{V_node6}
        echo "9" >%{V_node6}/installVersion
        %{l_gzip} -d -c %{SOURCE3} | %{l_tar} xf -
        mv node-v%{V_node5} %{V_node5}
        echo "9" >%{V_node5}/installVersion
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

