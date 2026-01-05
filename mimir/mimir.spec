##
##  mimir.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2026 OpenPKG Project <http://openpkg.org/>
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
%define       V_base 3.0.0
%define       V_snap 20251121

#   package information
Name:         mimir
Summary:      Prometheus Long-Term Storage
URL:          https://grafana.com/oss/mimir/
Vendor:       Grafana Labs
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      AGPL
Version:      %{V_base}.%{V_snap}
Release:      20251121

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/mimir/mimir-%{V_snap}.tar.xz
Source1:      mimir.yaml
Source2:      rc.mimir

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Grafana Mimir provides horizontally scalable, highly available,
    multi-tenant, long-term storage for Prometheus.

%track
    prog mimir = {
        version   = %{V_base}
        url       = https://github.com/grafana/mimir/releases
        regex     = tree/v(\d+\.\d+\.\d+)
    }

%prep
    %setup -q -n mimir

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/grafana/mimir
    go build -v -o bin/mimir       cmd/mimir/main.go
    go build -v -o bin/mimirtool   cmd/mimirtool/main.go
    go build -v -o bin/query-tee   cmd/query-tee/main.go
    go build -v -o bin/metaconvert cmd/metaconvert/main.go

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/mimir \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/mimir \
        $RPM_BUILD_ROOT%{l_prefix}/var/mimir/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/mimir/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/mimir/db

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/grafana/mimir/bin/mimirtool \
        $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        src/github.com/grafana/mimir/bin/mimir \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/
    %{l_shtool} install -c -s -m 755 \
        src/github.com/grafana/mimir/bin/query-tee \
        src/github.com/grafana/mimir/bin/metaconvert \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/mimir/

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE mimir.yaml} $RPM_BUILD_ROOT%{l_prefix}/etc/mimir/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.mimir} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/mimir/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/mimir' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/mimir/*'

%files -f files

%clean

%post
    if [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} mimir status 2>/dev/null`
        [ ".$mimir_active" = .yes ] && %{l_rc} mimir restart
    fi
    exit 0

%preun
    if [ $1 -eq 0 ]; then
        #   before erase, stop service and remove log files
        %{l_rc} mimir stop 2>/dev/null
        rm -rf $RPM_INSTALL_PREFIX/var/mimir/log/* >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/mimir/run/* >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/mimir/db/*  >/dev/null 2>&1 || true
    fi
    exit 0

