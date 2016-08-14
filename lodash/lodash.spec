##
##  lodash.spec -- OpenPKG RPM Package Specification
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
%define       V_lodash      4.15.0
%define       V_lodash_snap 20160814

#   package information
Name:         lodash
Summary:      Build-Tool for Lo-Dash JavaScript Library
URL:          http://lodash.com/
Vendor:       John-David Dalton et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        CompilerCompiler
License:      MIT
Version:      %{V_lodash}
Release:      20160814

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/lodash/lodash-%{V_lodash}-%{V_lodash_snap}.tar.gz
Source1:      lodash.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, node, git

%description
    This is the build-tool for the Lo-Dash library.

%track
    prog lodash = {
        version   = %{version}
        url       = https://github.com/lodash/lodash/releases
        regex     = (\d+.\d+\.\d+)-npm-packages\.tar\.gz
    }

%prep
    %setup -q -c

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/lodash
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE lodash.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/lodash
    cp -rp \
        node_modules/lodash-cli/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/lodash/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

