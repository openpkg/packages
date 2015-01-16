##
##  es6to5.spec -- OpenPKG RPM Package Specification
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
%define       V_es6to5      2.12.6
%define       V_es6to5_dist 2.12.6
%define       V_es6to5_snap 20150116

#   package information
Name:         es6to5
Summary:      ECMAScript 6 to ECMAScript 5 Transpiler
URL:          https://6to5.org/
Vendor:       Sebastian McKenzie
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      %{V_es6to5}
Release:      20150116

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/6to5/6to5-%{V_es6to5}-%{V_es6to5_snap}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101, node

%description
    This is an ECMAScript 6 to ECMAScript 5 transpiler.

%track
    prog es6to5 = {
        version   = %{version}
        url       = https://github.com/sebmck/6to5/releases
        regex     = v(\d+\.\d+\.d+)
    }

%prep
    %setup -q -c

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/es6to5
    cp -rp \
        node_modules/6to5/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/es6to5/
    ( echo "#!/bin/sh"
      echo "exec %{l_prefix}/lib/es6to5/bin/6to5/index.js \${1+\"\$@\"}"
    ) >6to5
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        6to5 $RPM_BUILD_ROOT%{l_prefix}/bin/6to5
    ( echo "#!/bin/sh"
      echo "exec %{l_prefix}/lib/es6to5/bin/6to5-node \${1+\"\$@\"}"
    ) >6to5-node
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        6to5-node $RPM_BUILD_ROOT%{l_prefix}/bin/6to5-node
    ( echo "#!/bin/sh"
      echo "exec %{l_prefix}/lib/es6to5/bin/6to5-runtime \${1+\"\$@\"}"
    ) >6to5-runtime
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        6to5-runtime $RPM_BUILD_ROOT%{l_prefix}/bin/6to5-runtime
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

