##
##  hyperledger-fabric.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg  1.4.2
%define       V_dist  20190831

#   package information
Name:         hyperledger-fabric
Summary:      Hyperledger Fabric Blockchain Platform
URL:          https://www.hyperledger.org/projects/fabric
Vendor:       Hyperledger Project
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        P2P
License:      Apache
Version:      %{V_opkg}.%{V_dist}
Release:      20190831

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/hyperledger-fabric/hyperledger-fabric-%{V_dist}.tar.xz
Patch0:       hyperledger-fabric.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Hyperledger Fabric is a platform for distributed ledger solutions,
    underpinned by a modular architecture delivering high degrees
    of confidentiality, resiliency, flexibility and scalability. It
    is designed to support pluggable implementations of different
    components, and accommodate the complexity and intricacies that
    exist across the economic ecosystem. Hyperledger Fabric delivers
    a uniquely elastic and extensible architecture, distinguishing it
    from alternative blockchain solutions. Planning for the future of
    enterprise blockchain requires building on top of a fully-vetted,
    open source architecture; Hyperledger Fabric is your starting point.

%track
    prog hyperledger-fabric:release = {
        version   = %{V_opkg}
        url       = https://github.com/hyperledger/fabric/releases
        regex     = v(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog hyperledger-fabric:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/hyperledger/
        regex     = hyperledger-fabric-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n hyperledger-fabric
    %patch -p0

%build
    #   build program
    %{l_shtool} subst -e 's;/bin/bash;%{l_bash};g' \
        src/github.com/hyperledger/fabric/scripts/goListFiles.sh
    export GOPATH=`pwd`
    cd src/github.com/hyperledger/fabric
    %{l_make} %{l_mflags} native IS_RELEASE=true DRUN=true

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        src/github.com/hyperledger/fabric/.build/bin/* \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

