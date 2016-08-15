##
##  gnatsd.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2016 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_gnatsd_base  0.9.2
%define       V_gnatsd_snap  20160815

#   package information
Name:         gnatsd
Summary:      NATS Messaging Server
URL:          http://nats.io/
Vendor:       Apcera Inc.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      MIT
Version:      %{V_gnatsd_base}
Release:      20160815

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/gnatsd/gnatsd-%{V_gnatsd_snap}.tar.xz
Source1:      rc.gnatsd
Source2:      gnatsd.conf

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    NATS is an open source, lightweight, high-performance cloud native
    infrastructure messaging system. It implements a highly scalable and
    elegant publish-subscribe (pub/sub) model. The performant nature of
    NATS make it an ideal base for building modern, reliable, scalable
    cloud native distributed systems. This is the high performance
    server for NATS.

%track
    prog gnatsd:base = {
        version   = %{V_gnatsd_base}
        url       = https://github.com/nats-io/gnatsd/releases
        regex     = v(\d+\.\d+\.\d+)
    }
    prog gnatsd:snap = {
        version   = %{V_gnatsd_snap}
        url       = http://download.openpkg.org/components/versioned/gnatsd/
        regex     = gnatsd-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n gnatsd

%build
    #   build program
    (   export GOPATH=`pwd`
        cd $GOPATH/src/github.com/nats-io/gnatsd
        go build -x
    ) || exit $?

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/gnatsd \
        $RPM_BUILD_ROOT%{l_prefix}/var/gnatsd/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/gnatsd/log

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/nats-io/gnatsd/gnatsd \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.gnatsd} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE gnatsd.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/gnatsd/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/gnatsd/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/gnatsd/*'

%files -f files

%clean

%post
    if [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} gnatsd status 2>/dev/null`
        [ ".$gnatsd_active" = .yes ] && %{l_rc} gnatsd restart
    fi
    exit 0

%preun
    if [ $1 -eq 0 ]; then
        #   before erase, stop service and remove log files
        %{l_rc} gnatsd stop 2>/dev/null
        rm -rf $RPM_INSTALL_PREFIX/var/gnatsd/log/*  >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/gnatsd/run/*  >/dev/null 2>&1 || true
    fi
    exit 0

