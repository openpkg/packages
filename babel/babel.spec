##
##  babel.spec -- OpenPKG RPM Package Specification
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
%define       V_babel      5.6.23
%define       V_babel_dist 5.6.23
%define       V_babel_snap 20150718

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
Release:      20150718

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/babel/babel-%{V_babel}-%{V_babel_snap}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101
PreReq:       OpenPKG, openpkg >= 20140101, node

%description
    This is an ECMAScript 6 to ECMAScript 5 transpiler.
    It was formerly known as 6to5.

%track
    prog babel = {
        version   = %{version}
        url       = https://github.com/babel/babel/releases
        regex     = v(\d+\.\d+\.d+)
    }

%prep
    %setup -q -c

%build
    rm -rf node_modules/babel/test

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/babel
    cp -rp \
        node_modules/babel/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/babel/
    ( echo "#!/bin/sh"
      echo "exec %{l_prefix}/lib/babel/bin/babel/index.js \${1+\"\$@\"}"
    ) >babel
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        babel $RPM_BUILD_ROOT%{l_prefix}/bin/babel
    ( echo "#!/bin/sh"
      echo "exec %{l_prefix}/lib/babel/bin/babel-node \${1+\"\$@\"}"
    ) >babel-node
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        babel-node $RPM_BUILD_ROOT%{l_prefix}/bin/babel-node
    ( echo "#!/bin/sh"
      echo "exec %{l_prefix}/lib/babel/bin/babel-runtime \${1+\"\$@\"}"
    ) >babel-runtime
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        babel-runtime $RPM_BUILD_ROOT%{l_prefix}/bin/babel-runtime
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

