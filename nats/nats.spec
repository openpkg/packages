##
##  nats.spec -- OpenPKG RPM Package Specification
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
%define       V_nats_base  0.7.2
%define       V_nats_snap  20160416

#   package information
Name:         nats
Summary:      Messaging Server
URL:          http://nats.io/
Vendor:       Apcera Inc.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      MIT
Version:      %{V_nats_base}
Release:      20160417

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/nats/nats-%{V_nats_snap}.tar.xz
Source1:      nats.conf
Source2:      rc.nats

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    NATS is an open source, lightweight, high-performance cloud native
    infrastructure messaging system. It implements a highly scalable and
    elegant publish-subscribe (pub/sub) model. The performant nature of
    NATS make it an ideal base for building modern, reliable, scalable
    cloud native distributed systems.

%track
    prog nats:release = {
        version   = %{V_nats_base}
        url       = https://github.com/nats-io/gnatsd/releases
        regex     = v(\d+\.\d+\.\d+)
    }
    prog nats:snapshot = {
        version   = %{V_nats_snap}
        url       = http://download.openpkg.org/components/versioned/nats/
        regex     = nats-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n nats

%build
    #   build program
    export GOPATH=`pwd`
    cd $GOPATH/src/github.com/nats-io/gnatsd
    go build -x -o gnatsd gnatsd.go

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/nats \
        $RPM_BUILD_ROOT%{l_prefix}/var/nats/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/nats/run \
        $RPM_BUILD_ROOT%{l_prefix}/sbin

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/nats-io/gnatsd/gnatsd \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE nats.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/nats/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.nats} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/nats/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/nats/*'

%files -f files

%clean

