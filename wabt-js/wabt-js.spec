##
##  wabt-js.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2026 OpenPKG Project <http://openpkg.org/>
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
%define       V_wabt_js      1.0.20
%define       V_wabt_js_snap 20210105

#   package information
Name:         wabt-js
Summary:      Node Port of Web Assembly Binary Toolkit (WABT)
URL:          https://github.com/AssemblyScript/wabt.js
Vendor:       AssemblyScript
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      %{V_wabt_js}
Release:      20230104

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/wabt-js/wabt-js-%{V_wabt_js}-%{V_wabt_js_snap}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, node-openpkg
PreReq:       OpenPKG, openpkg >= 20160101, node

%description
    This is a Node port of the WebAssembly Binary Toolkit (WABT).

%track
    prog wabst-js = {
        version   = %{V_wabt_js}-%{V_wabt_js_snap}
        url       = http://download.openpkg.org/components/versioned/wabt-js/
        regex     = wabt-js-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c

%build
    %{l_prefix}/bin/node-openpkg squeeze -n "default:safe"
    %{l_shtool} subst \
        -e 's;#!/usr/bin/env node;#!%{l_prefix}/bin/node;g' \
        node_modules/wabt/bin/*

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/wabt-js
    %{l_prefix}/bin/node-openpkg install \
        %{l_prefix}/lib/wabt-js/
    ln  $RPM_BUILD_ROOT%{l_prefix}/lib/wabt-js/wabt/bin/* \
        $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

