##
##  hyperledger-burrow.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg  0.20.0
%define       V_dist  20180812

#   package information
Name:         hyperledger-burrow
Summary:      Hyperledger Burrow
URL:          https://github.com/hyperledger/burrow
Vendor:       Monax, Hyperledger Project
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        P2P
License:      Apache
Version:      %{V_opkg}.%{V_dist}
Release:      20180812

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/hyperledger-burrow/hyperledger-burrow-%{V_dist}.tar.xz
Patch0:       hyperledger-burrow.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Hyperledger Burrow is a permissioned Ethereum smart-contract
    blockchain node. It executes Ethereum smart contract code on a
    permissioned virtual machine. Burrow provides transaction finality
    and high transaction throughput on a proof-of-stake Tendermint
    consensus engine.

%track
    prog hyperledger-burrow:release = {
        version   = %{V_opkg}
        url       = https://github.com/hyperledger/burrow/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog hyperledger-burrow:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/hyperledger-burrow/
        regex     = hyperledger-burrow-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n hyperledger-burrow
    %patch -p0

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/hyperledger/burrow
    %{l_make} %{l_mflags} SHELL=%{l_bash} build

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        src/github.com/hyperledger/burrow/bin/burrow \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

