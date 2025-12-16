##
##  dasel.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2025 OpenPKG Project <http://openpkg.org/>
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

#   package information
%define       V_dasel_base  3.0.0
%define       V_dasel_snap  20251216

#   package information
Name:         dasel
Summary:      YAML/JSON/TOML/XML Convert/Query/Edit/Delete Tool
URL:          https://daseldocs.tomwright.me/
Vendor:       Tom Wright
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Text
License:      MIT
Version:      %{V_dasel_base}.%{V_dasel_snap}
Release:      20251216

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/dasel/dasel-%{V_dasel_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Select, put and delete data from JSON, TOML, YAML, XML and CSV files
    with a single tool. Also supports conversion between formats.

%track
    prog dasel:base = {
        version   = %{V_dasel_base}
        url       = https://github.com/TomWright/dasel/releases
        regex     = tree/v(\d+\.\d+\.\d+)
    }
    prog dasel:snap = {
        version   = %{V_dasel_snap}
        url       = http://download.openpkg.org/components/versioned/dasel/
        regex     = dasel-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n dasel

%build
    #   build program
    export GOPATH=`pwd`
    cd $GOPATH/src/github.com/TomWright/dasel
    go build -v -o dasel .

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/TomWright/dasel/dasel \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

