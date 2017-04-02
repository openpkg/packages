##
##  njx.spec -- OpenPKG RPM Package Specification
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
%define       V_njx      0.2.2
%define       V_njx_snap 20170402

#   package information
Name:         njx
Summary:      Nunjucks/YAML-based File Generator
URL:          https://github.com/subfuzion/njx
Vendor:       Tony Pujals
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Text
License:      MIT
Version:      %{V_njx}
Release:      20170402

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/njx/njx-%{V_njx}-%{V_njx_snap}.tar.xz
Source1:      njx.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, node, node-openpkg
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    A simple CLI for generating files based on YAML/JSON input and
    Nunjucks templates.

%track
    prog njx:release = {
        version   = %{V_njx}
        url       = https://github.com/subfuzion/njx/releases
        regex     = (__VER__)\.tar\.gz
    }
    prog njx:snapshot = {
        version   = %{V_njx}-%{V_njx_snap}
        url       = http://download.openpkg.org/components/versioned/njx/
        regex     = njx-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -c

%build
    %{l_prefix}/bin/node-openpkg squeeze

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/njx
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE njx.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/njx
    %{l_prefix}/bin/node-openpkg install \
        %{l_prefix}/lib/njx/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

