##
##  node-gyp.spec -- OpenPKG RPM Package Specification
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
%define       V_node_gyp      3.5.0
%define       V_node_gyp_snap 20170115

#   package information
Name:         node-gyp
Summary:      Node Native Add-On Build Tool
URL:          https://github.com/TooTallNate/node-gyp
Vendor:       Nathan Rajlich
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      %{V_node_gyp}
Release:      20170117

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/node-gyp/node-gyp-%{V_node_gyp}-%{V_node_gyp_snap}.tar.gz
Source1:      node-gyp.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, node-openpkg
PreReq:       OpenPKG, openpkg >= 20160101, node, python

%description
    node-gyp is a cross-platform command-line tool written in Node.js
    for compiling native addon modules for Node.js. It bundles the gyp
    project used by the Chromium team and takes away the pain of dealing
    with the various differences in build platforms.

%track
    prog node-gyp = {
        version   = %{version}
        url       = https://github.com/TooTallNate/node-gyp/releases
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -c

%build
    %{l_shtool} subst \
        -e 's;/bin/bash;%{l_bash};g' \
        -e 's;exec python;exec %{l_prefix}/bin/python;g' \
        node_modules/node-gyp/gyp/gyp
    %{l_prefix}/bin/node-openpkg squeeze -n "default:safe"

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node-gyp
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE node-gyp.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/node-gyp
    %{l_prefix}/bin/node-openpkg install \
        %{l_prefix}/lib/node-gyp/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

