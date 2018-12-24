##
##  netcap.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2018 OpenPKG Project <http://openpkg.org/>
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
%define       V_opkg  0.0.0
%define       V_dist  20181224

#   package information
Name:         netcap
Summary:      Network Package Analyzer
URL:          https://github.com/dreadl0ck/netcap
Vendor:       Philipp Mieden
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      GPL
Version:      %{V_opkg}.%{V_dist}
Release:      20181224

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/netcap/netcap-%{V_dist}.tar.xz
Patch0:       netcap.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    The Netcap (NETwork CAPture) framework efficiently converts a stream
    of network packets into highly accessible type-safe structured
    data that represent specific protocols or custom abstractions.
    These audit records can be stored on disk or exchanged over the
    network, and are well suited as a data source for machine learning
    algorithms. Since parsing of untrusted input can be dangerous and
    network data is potentially malicious, implementation was performed
    in a programming language that provides a garbage collected memory
    safe runtime.

%track
    prog netcap:release = {
        version   = %{V_opkg}
        url       = https://github.com/dreadl0ck/netcap/releases
        regex     = (__VER__)\.tar\.gz
    }
    prog netcap:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/netcap/
        regex     = netcap-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n netcap
    %patch -p0

%build
    #   build program
    export GOPATH=`pwd`
    go build -x -o netcap src/github.com/dreadl0ck/netcap/cmd/*.go

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        netcap $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

