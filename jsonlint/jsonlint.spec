##
##  jsonlint.spec -- OpenPKG RPM Package Specification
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
%define       V_jsonlint      1.6.2
%define       V_jsonlint_snap 20151128

#   package information
Name:         jsonlint
Summary:      JavaScript Linting Tool
URL:          http://zaach.github.io/jsonlint/
Vendor:       Zack Carter
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      %{V_jsonlint}
Release:      20151128

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/jsonlint/jsonlint-%{V_jsonlint}-%{V_jsonlint_snap}.tar.gz
Source1:      jsonlint.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101, node

%description
    JSONLint is a JavaScript program that checks the validity of
    JavaScript Object Notation (JSON) files.

%track
    prog jsonlint = {
        version   = %{version}
        url       = https://github.com/zaach/jsonlint/tags
        regex     = v(\d+\.\d+\.d+)
    }

%prep
    %setup -q -c

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/jsonlint
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE jsonlint.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/jsonlint
    cp -rp \
        node_modules/jsonlint/package.json \
        node_modules/jsonlint/lib \
        node_modules/jsonlint/node_modules \
        $RPM_BUILD_ROOT%{l_prefix}/lib/jsonlint/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

