##
##  influxdb.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2015 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_influxdb_base      0.8.8
%define       V_influxdb_snap      20150114
%define       V_influxdb_cli_snap  20150115

#   package information
Name:         influxdb
Summary:      Time-Series Database Server
URL:          http://influxdb.com/
Vendor:       Paul Dix & Errplane Inc.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      MIT
Version:      %{V_influxdb_base}
Release:      20150115

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/influxdb/influxdb-%{V_influxdb_snap}.tar.xz
Source1:      http://download.openpkg.org/components/versioned/influxdb/influxdb-cli-%{V_influxdb_cli_snap}.tar.xz
Source2:      rc.influxdb
Source3:      influxdb.conf
Source4:      influxdb.pem

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101, go
PreReq:       OpenPKG, openpkg >= 20140101

%description
    InfluxDB is a distributed Time-Series, Metrics and Real-Time
    Analytics Database based the RAFT consensus algorithm.

%track
    prog influxdb:influxdb = {
        version   = %{V_influxdb_snap}
        url       = http://influxdb.com/download/
        regex     = influx-(__VER__)\.src\.tar\.gz
    }
    prog influxdb:influxdb-cli = {
        version   = %{V_influxdb_cli_snap}
        url       = https://github.com/Dieterbe/influx-cli/releases
        regex     = influx-cli-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n influxdb
    %setup -q -n influxdb -T -D -a 1

%build
    #   build program
    %{l_shtool} subst \
        -e 's;/etc/influxdb.conf;%{l_prefix}/etc/influxdb/influxdb.conf;' \
        src/github.com/influxdb/influxdb/cmd/influxd/main.go
    (   rm -f src/github.com/influxdb/influxdb/cmd/influxd/profile.go
        export GOPATH=`pwd`
        cd $GOPATH/src/github.com/influxdb/influxdb
        go build -x -o influxdb cmd/influxd/*.go
        go build -x -o influxdb-benchmark cmd/benchmark/*.go
    ) || exit $?
    (   cd influxdb-cli
        export GOPATH=`pwd`
        cd $GOPATH/src/github.com/Dieterbe/influx-cli
        go build -x -o influxdb-cli *.go
    ) || exit $?

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/influxdb \
        $RPM_BUILD_ROOT%{l_prefix}/var/influxdb/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/influxdb/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/influxdb/db/data \
        $RPM_BUILD_ROOT%{l_prefix}/var/influxdb/db/raft \
        $RPM_BUILD_ROOT%{l_prefix}/var/influxdb/db/state \
        $RPM_BUILD_ROOT%{l_prefix}/var/influxdb/db/wal

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/influxdb/influxdb/influxdb \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/
    %{l_shtool} install -c -s -m 755 \
        src/github.com/influxdb/influxdb/influxdb-benchmark \
        influxdb-cli/src/github.com/Dieterbe/influx-cli/influxdb-cli \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.influxdb} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE influxdb.conf} \
        %{SOURCE influxdb.pem} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/influxdb/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/influxdb/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/influxdb/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/influxdb/*/*'

%files -f files

%clean

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} influxdb status 2>/dev/null`
    [ ".$influxdb_active" = .yes ] && %{l_rc} influxdb restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} influxdb stop 2>/dev/null
    rm -rf $RPM_INSTALL_PREFIX/var/influxdb/log/*  >/dev/null 2>&1 || true
    rm -rf $RPM_INSTALL_PREFIX/var/influxdb/run/*  >/dev/null 2>&1 || true
    rm -rf $RPM_INSTALL_PREFIX/var/influxdb/db/*/* >/dev/null 2>&1 || true
    exit 0

