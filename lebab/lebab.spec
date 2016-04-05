##
##  lebab.spec -- OpenPKG RPM Package Specification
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
%define       V_lebab      1.1.1
%define       V_lebab_dist 1.1.1
%define       V_lebab_snap 20160402

#   package information
Name:         lebab
Summary:      ECMAScript 5 to ECMAScript 6 Converter
URL:          https://lebab.io/
Vendor:       Mohamad Mohebifar
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      %{V_lebab}
Release:      20160405

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/lebab/lebab-%{V_lebab_dist}-%{V_lebab_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    This is an ECMAScript 5 to ECMAScript 6 converter.

%track
    prog lebab:release = {
        version   = %{V_lebab_dist}
        url       = https://github.com/mohebifar/lebab/releases
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
    }
    prog lebab:snapshot = {
        version   = %{V_lebab_snap}
        url       = http://download.openpkg.org/components/versioned/lebab/
        regex     = lebab-\d+\.\d+\.\d+-(\d+\.\d+\.\d+)\.tar\.xz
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
        $RPM_BUILD_ROOT%{l_prefix}/lib/lebab
    cp -rp \
        node_modules/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/lebab/
    ( echo "#!/bin/sh"
      echo "NODE_PATH=%{l_prefix}/lib/lebab; export NODE_PATH"
      echo "exec %{l_prefix}/lib/lebab/lebab/bin/index.js \${1+\"\$@\"}"
    ) >lebab
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        lebab $RPM_BUILD_ROOT%{l_prefix}/bin/lebab
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

