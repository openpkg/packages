##
##  tendermint.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg  0.17.1
%define       V_dist  20180331

#   package information
Name:         tendermint
Summary:      Tendermint Blockchain Platform
URL:          https://tendermint.com/
Vendor:       Tendermint Project
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        P2P
License:      Apache
Version:      %{V_opkg}
Release:      20180331

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/tendermint/tendermint-%{V_dist}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    The Tendermint Blockchain Platform provides Byzantine fault-tolerant
    replicated state machines. Tendermint Core is a Byzantine Fault
    Tolerant (BFT) middleware that takes a state transition machine and
    securely replicates it on many machines.

%track
    prog tendermint:release = {
        version   = %{V_opkg}
        url       = https://github.com/tendermint/tendermint/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog tendermint:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/tendermint/
        regex     = tendermint-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n tendermint

%build
    #   build program
    export GOPATH=`pwd`
    go build -x -o tendermint \
        src/github.com/tendermint/tendermint/cmd/tendermint/*.go
    go build -x -o abci-cli \
        src/github.com/tendermint/abci/cmd/abci-cli/*.go

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/sbin
    %{l_shtool} install -c -s -m 755 \
        tendermint $RPM_BUILD_ROOT%{l_prefix}/sbin/
    %{l_shtool} install -c -s -m 755 \
        abci-cli $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

