##
##  ghostunnel.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2024 OpenPKG Project <http://openpkg.org/>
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
%define       V_ghostunnel_base  1.6.1
%define       V_ghostunnel_snap  20220616

#   package information
Name:         ghostunnel
Summary:      TLS Proxy Client/Server
URL:          https://github.com/square/ghostunnel
Vendor:       Square Inc.
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Cryptography
License:      Apache
Version:      %{V_ghostunnel_base}.%{V_ghostunnel_snap}
Release:      20220616

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/ghostunnel/ghostunnel-%{V_ghostunnel_snap}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Ghostunnel is a simple TLS proxy with mutual authentication support
    for securing non-TLS backend applications. Ghostunnel supports two
    modes, client mode and server mode. Ghostunnel in server mode runs
    in front of a backend server and accepts TLS-secured connections,
    which are then proxied to the (insecure) backend. A backend can be
    a TCP domain/port or a UNIX domain socket. Ghostunnel in client
    mode accepts (insecure) connections through a TCP or UNIX domain
    socket and proxies them to a TLS-secured service. In other words,
    ghostunnel(1) is a replacement for stunnel(1).

%track
    prog ghostunnel = {
        version   = %{V_ghostunnel_base}
        url       = https://github.com/square/ghostunnel/releases
        regex     = v(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n ghostunnel

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/square/ghostunnel
    go build -v \
        -ldflags '-X main.version=%{version}' \
        -o ghostunnel \
        .

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        src/github.com/square/ghostunnel/ghostunnel \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

