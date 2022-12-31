##
##  vegeta.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2023 OpenPKG Project <http://openpkg.org/>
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
%define       V_opkg  12.8.4
%define       V_dist  20201012

#   package information
Name:         vegeta
Summary:      HTTP Load Testing Tool
URL:          https://github.com/tsenart/vegeta
Vendor:       Tomas Senart
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      MIT
Version:      %{V_opkg}.%{V_dist}
Release:      20201012

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/vegeta/vegeta-%{V_dist}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Vegeta is a versatile HTTP load testing tool built out of a need to
    drill HTTP services with a constant request rate.

%track
    prog vegeta:release = {
        version   = %{V_opkg}
        url       = https://github.com/tsenart/vegeta/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog vegeta:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/vegeta/
        regex     = vegeta-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n vegeta

%build
    #   build program
    export GOPATH=`pwd`
    rm -f src/github.com/tsenart/vegeta/attack_windows.go
    rm -f src/github.com/tsenart/vegeta/report_windows.go
    go build -v -o vegeta src/github.com/tsenart/vegeta/*.go

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        vegeta $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

