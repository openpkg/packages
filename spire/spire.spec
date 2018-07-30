##
##  spire.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg  0.6.1
%define       V_dist  20180730

#   package information
Name:         spire
Summary:      SPIFFE Runtime Environment (SPIRE)
URL:          https://github.com/spiffe/spire
Vendor:       Scytale
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Cryptography
License:      Apache
Version:      %{V_opkg}.%{V_dist}
Release:      20180730

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/spire/spire-%{V_dist}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    SPIRE (the SPIFFE Runtime Environment) is a tool-chain for
    establishing trust between software systems across a wide variety
    of hosting platforms. Concretely, SPIRE exposes the SPIFFE Workload
    API, which can attest running software systems and issue SPIFFE IDs
    and SVIDs to them. This in turn allows two workloads to establish
    trust between each other, for example by establishing an mTLS
    connection or by signing and verifying a JWT token.

%track
    prog spire:release = {
        version   = %{V_opkg}
        url       = https://github.com/spiffe/spire/releases
        regex     = (__VER__)\.tar\.gz
    }
    prog spire:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/spire/
        regex     = spire-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n spire

%build
    #   build program
    export GOPATH=`pwd`
    go build -x -o spire-agent  src/github.com/spiffe/spire/cmd/spire-agent/main.go
    go build -x -o spire-server src/github.com/spiffe/spire/cmd/spire-server/main.go

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/sbin
    %{l_shtool} install -c -s -m 755 \
        spire-agent $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        spire-server $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

