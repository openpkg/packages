##
##  ghostunnel.spec -- OpenPKG RPM Package Specification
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
Version:      1.2.1
Release:      20180730

#   list of sources
Source0:      https://github.com/square/ghostunnel/archive/v%{version}.tar.gz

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
    ghostunnel is a replacement for stunnel.

%track
    prog ghostunnel = {
        version   = %{version}
        url       = https://github.com/square/ghostunnel/releases
        regex     = v(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    #   build program
    export GOPATH=`pwd`
    mkdir -p $GOPATH/src/github.com/square
    ln -s ../../.. $GOPATH/src/github.com/square/ghostunnel
    go build -x -o ghostunnel github.com/square/ghostunnel

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        ghostunnel $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

