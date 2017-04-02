##
##  npm-check-updates.spec -- OpenPKG RPM Package Specification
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
%define       V_npm_check_updates      2.10.4
%define       V_npm_check_updates_snap 20170402

#   package information
Name:         npm-check-updates
Summary:      Node Package Update Checking Tool
URL:          https://github.com/tjunnone/npm-check-updates
Vendor:       Tomas Junnonen
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Archiver
License:      MIT
Version:      %{V_npm_check_updates}
Release:      20170402

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/npm-check-updates/npm-check-updates-%{V_npm_check_updates}-%{V_npm_check_updates_snap}.tar.gz
Source1:      npm-check-updates.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, node-openpkg
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    npm-check-updates is a tool that allows you to find the latest
    versions of dependencies, regardless of any version constraints in
    your package.json file (unlike npm itself).

%track
    prog npm-check-updates = {
        version   = %{version}
        url       = https://github.com/twitter/npm-check-updates/tags
        regex     = (\d+\.\d+\.\d+)
    }

%prep
    %setup -q -c

%build
    %{l_prefix}/bin/node-openpkg squeeze

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/npm-check-updates
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE npm-check-updates.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/npm-check-updates
    %{l_prefix}/bin/node-openpkg install \
        %{l_prefix}/lib/npm-check-updates/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

