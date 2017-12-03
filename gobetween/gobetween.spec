##
##  gobetween.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_opkg  0.5.0
%define       V_dist  20171203

#   package information
Name:         gobetween
Summary:      Reverse Proxy Server
URL:          http://gobetween.io/
Vendor:       Yaroslav Pogrebnyak, Nick Doikov, Ievgen Ponomarenko
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      MIT
Version:      %{V_opkg}.%{V_dist}
Release:      20171203

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/gobetween/gobetween-%{V_dist}.tar.xz
Source1:      rc.gobetween
Source2:      gobetween.toml
Patch0:       gobetween.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    GoBetween is a modern and minimalistic load balancer and
    reverse-proxy for the Cloud era. It features: fast Layer-4 Load
    Balancing (TCP, TCP/PROXY, TLS, UDP), Clear & Flexible Configuration
    (TOML, JSON), Management REST API, Service Discovery (Static,
    Consul, DNS SRV), Healthchecks, and Load Balancing (Weighted,
    Round-Robin, IPHash, LeastConn, LeasBandwidth).

%track
    prog gobetween:release = {
        version   = %{V_opkg}
        url       = https://github.com/yyyar/gobetween/releases
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
    }
    prog gobetween:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/gobetween/
        regex     = gobetween-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n gobetween
    %patch -p0

%build
    #   build program
    export GOPATH=`pwd`
    go build \
        -x \
        -ldflags '-X main.version=%{V_opkg}' \
        -o gobetween \
        src/github.com/yyyar/gobetween/src/main.go

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/gobetween \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/var/gobetween/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/gobetween/run

    #   install program
    %{l_shtool} install -c -s -m 755 \
        gobetween $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE gobetween.toml} $RPM_BUILD_ROOT%{l_prefix}/etc/gobetween/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.gobetween} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/gobetween/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/gobetween/*'

%files -f files

%clean

%post
    if [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} gobetween status 2>/dev/null`
        [ ".$gobetween_active" = .yes ] && %{l_rc} gobetween restart
    fi
    exit 0

%preun
    #   before erase, stop service and remove log files
    if [ $1 -eq 0 ]; then
        %{l_rc} gobetween stop 2>/dev/null
        rm -f $RPM_INSTALL_PREFIX/var/gobetween/log/* >/dev/null 2>&1 || true
        rm -f $RPM_INSTALL_PREFIX/var/gobetween/run/* >/dev/null 2>&1 || true
    fi
    exit 0

