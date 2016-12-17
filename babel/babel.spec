##
##  babel.spec -- OpenPKG RPM Package Specification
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
%define       V_babel      6.21.0
%define       V_babel_dist 6.21.0
%define       V_babel_snap 20161217

#   package information
Name:         babel
Summary:      ECMAScript 6 to ECMAScript 5 Transpiler
URL:          https://babeljs.io/
Vendor:       Sebastian McKenzie
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      %{V_babel}
Release:      20161217

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/babel/babel-%{V_babel}-%{V_babel_snap}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    This is an ECMAScript 6 to ECMAScript 5 transpiler.
    It was formerly known as 6to5.

%track
    prog babel = {
        version   = %{version}
        url       = https://github.com/babel/babel/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -c

%build
    find . -name example -type d -print | xargs rm -rf
    find . -name test -type d -print | xargs rm -rf
    find . -name .npmignore -type f -print | xargs rm -f
    find . -name LICENCE -type f -print | xargs rm -f
    find . -name LICENSE -type f -print | xargs rm -f
    find . -name LICENSE.txt -type f -print | xargs rm -f
    find . -name LICENSE.md -type f -print | xargs rm -f
    find . -name license.md -type f -print | xargs rm -f
    find . -name license -type f -print | xargs rm -f
    find . -name CHANGELOG.md -type f -print | xargs rm -f
    find . -name README -type f -print | xargs rm -f
    find . -name README.md -type f -print | xargs rm -f
    find . -name readme.md -type f -print | xargs rm -f
    find . -name .travis.yml -type f -print | xargs rm -f
    find . -name .jshintrc -type f -print | xargs rm -f

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/babel
    cp -rp \
        node_modules/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/babel/
    ( echo "#!/bin/sh"
      echo "NODE_PATH=%{l_prefix}/lib/babel; export NODE_PATH"
      echo "exec %{l_prefix}/bin/node %{l_prefix}/lib/babel/babel-cli/bin/babel.js \${1+\"\$@\"}"
    ) >babel
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        babel $RPM_BUILD_ROOT%{l_prefix}/bin/babel
    ( echo "#!/bin/sh"
      echo "NODE_PATH=%{l_prefix}/lib/babel; export NODE_PATH"
      echo "exec %{l_prefix}/bin/node %{l_prefix}/lib/babel/babel-cli/bin/babel-node.js \${1+\"\$@\"}"
    ) >babel-node
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        babel-node $RPM_BUILD_ROOT%{l_prefix}/bin/babel-node
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

