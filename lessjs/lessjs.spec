##
##  lessjs.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2012 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_base 1.3.0
%define       V_snap 20120414
%define       V_git  cb78933

#   package information
Name:         lessjs
Summary:      Less Style-Sheet Language
URL:          http://lesscss.org/
Vendor:       Alexis Sellier
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      Apache
Version:      %{V_base}
Release:      20120414

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/lessjs/lessjs-%{V_snap}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101
BuildPreReq:  node
PreReq:       node

%description
    LESS is a dynamic stylesheet language which run-time or build-time
    compiles down to regular Cascading Style Sheets (CSS).

%track
    prog lessjs = {
        version   = %{V_git}
        url       = http://download.openpkg.org/components/versioned/
        regex     = lessjs-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n cloudhead-less.js-%{V_git}

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/lessjs \
        $RPM_BUILD_ROOT%{l_prefix}/share/lessjs
    %{l_shtool} install -c -m 755 \
        -e 's;../lib/less;%{l_prefix}/lib/lessjs;g' \
        -e 's;/usr/bin/env node;%{l_prefix}/bin/node;' \
        bin/lessc $RPM_BUILD_ROOT%{l_prefix}/bin/
    cp -r lib/less/* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/lessjs/
    %{l_shtool} install -c -m 644 \
        dist/less-%{V_base}.js \
        dist/less-%{V_base}.min.js \
        $RPM_BUILD_ROOT%{l_prefix}/share/lessjs/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

