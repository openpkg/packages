##
##  gnatsd-ss.spec -- OpenPKG RPM Package Specification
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

#   package information
%define       V_gnatsd_ss_base  0.9.6
%define       V_gnatsd_ss_snap  20170217

#   package information
Name:         gnatsd-ss
Summary:      NATS Streaming Server
URL:          http://nats.io/
Vendor:       Apcera Inc.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      MIT
Version:      %{V_gnatsd_ss_base}
Release:      20170217

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/gnatsd/nats-streaming-server-%{V_gnatsd_ss_snap}.tar.xz
Source1:      rc.gnatsd-ss
Source2:      gnatsd-ss.conf

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    NATS is an open source, lightweight, high-performance cloud native
    infrastructure messaging system. It implements a highly scalable and
    elegant publish-subscribe (pub/sub) model. The performant nature of
    NATS make it an ideal base for building modern, reliable, scalable
    cloud native distributed systems. This is the high performance
    streaming server for NATS.

%track
    prog gnatsd-ss:base = {
        version   = %{V_gnatsd_ss_base}
        url       = https://github.com/nats-io/nats-streaming-server/releases
        regex     = v(\d+\.\d+\.\d+)
    }
    prog gnatsd-ss:snap = {
        version   = %{V_gnatsd_ss_snap}
        url       = http://download.openpkg.org/components/versioned/gnatsd/
        regex     = nats-streaming-server-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n nats-streaming-server

%build
    #   build program
    (   export GOPATH=`pwd`
        cd $GOPATH/src/github.com/nats-io/nats-streaming-server
        go build -x
    ) || exit $?

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/gnatsd-ss \
        $RPM_BUILD_ROOT%{l_prefix}/var/gnatsd-ss/data \
        $RPM_BUILD_ROOT%{l_prefix}/var/gnatsd-ss/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/gnatsd-ss/log

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/nats-io/nats-streaming-server/nats-streaming-server \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/gnatsd-ss

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.gnatsd-ss} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE gnatsd-ss.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/gnatsd-ss/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/gnatsd-ss/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/gnatsd-ss/*'

%files -f files

%clean

%post
    if [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} gnatsd-ss status 2>/dev/null`
        [ ".$gnatsd_ss_active" = .yes ] && %{l_rc} gnatsd-ss restart
    fi
    exit 0

%preun
    if [ $1 -eq 0 ]; then
        #   before erase, stop service and remove log files
        %{l_rc} gnatsd-ss stop 2>/dev/null
        rm -rf $RPM_INSTALL_PREFIX/var/gnatsd-ss/log/*  >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/gnatsd-ss/run/*  >/dev/null 2>&1 || true
    fi
    exit 0

