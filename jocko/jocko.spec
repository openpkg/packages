##
##  jocko.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg  0.0.1
%define       V_dist  20171221

#   package information
Name:         jocko
Summary:      Kafka-Compatible Distributed Commit-Log Server
URL:          https://github.com/travisjeffery/jocko
Vendor:       Travis Jeffery
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      BSD
Version:      %{V_opkg}.%{V_dist}
Release:      20171221

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/jocko/jocko-%{V_dist}.tar.xz
Source1:      rc.jocko
Source2:      jocko.conf
Patch0:       jocko.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Jocko is a re-implementation of the Kafka distributed commit-log
    service in Go. It is protocol-compatible with Kafka, so Kafka
    clients and services work with Jocko. But Jocko is easier to operate
    as it does not depend on Zookeeper and instead uses Serf and RAFT
    internally.

%track
    prog jocko:release = {
        version   = %{V_opkg}
        url       = https://github.com/travisjeffery/jocko/releases
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
    }
    prog jocko:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/jocko/
        regex     = jocko-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n jocko
    %patch -p0

%build
    #   build program
    export GOPATH=`pwd`
    go build -x -o jocko \
        src/github.com/travisjeffery/jocko/cmd/jocko/*.go

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/jocko \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/var/jocko/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/jocko/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/jocko/db

    #   install program
    %{l_shtool} install -c -s -m 755 \
        jocko $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   install configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE jocko.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/jocko/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.jocko} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/jocko/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/jocko/*'

%files -f files

%clean

%post
    if [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} jocko status 2>/dev/null`
        [ ".$jocko_active" = .yes ] && %{l_rc} jocko restart
    fi
    exit 0

%preun
    #   before erase, stop service and remove log files
    if [ $1 -eq 0 ]; then
        %{l_rc} jocko stop 2>/dev/null
        rm -f  $RPM_INSTALL_PREFIX/var/jocko/log/* >/dev/null 2>&1 || true
        rm -f  $RPM_INSTALL_PREFIX/var/jocko/run/* >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/jocko/db/*  >/dev/null 2>&1 || true
    fi
    exit 0

