##
##  livekit.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2025 OpenPKG Project <http://openpkg.org/>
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
%define       V_livekit_base  1.9.9
%define       V_livekit_snap  20251218

#   package information
Name:         livekit
Summary:      WebRTC Server
URL:          https://livekit.io/
Vendor:       LiveKit Inc.
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Multimedia
License:      Apache
Version:      %{V_livekit_base}.%{V_livekit_snap}
Release:      20251218

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/livekit/livekit-%{V_livekit_snap}.tar.xz
Source1:      livekit.yaml
Source2:      rc.livekit

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    LiveKit is an Open Source WebRTC stack that gives you everything
    needed to build scalable and real-time video, audio, and data
    experiences in your applications. This is the SFU server component
    of LiveKit which is also used for the LiveKit Cloud. Various SDKs
    exists for connecting to this LiveKit SFU server.

%track
    prog livekit:base = {
        version   = %{V_livekit_base}
        url       = https://github.com/livekit/livekit/releases
        regex     = tree/v(\d+\.\d+\.\d+)
    }
    prog livekit:snap = {
        version   = %{V_livekit_snap}
        url       = http://download.openpkg.org/components/versioned/livekit/
        regex     = livekit-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n livekit

%build
    #   build program
    export GOPATH=`pwd`
    cd $GOPATH/src/github.com/livekit/livekit
    go build -v -o livekit cmd/server/main.go cmd/server/commands.go

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/livekit \
        $RPM_BUILD_ROOT%{l_prefix}/var/livekit/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/livekit/run

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/livekit/livekit/livekit \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   install configuration files
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE livekit.yaml} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/livekit/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.livekit} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/livekit/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/livekit/*'

%files -f files

%clean

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} livekit status 2>/dev/null`
    [ ".$livekit_active" = .yes ] && %{l_rc} livekit restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} livekit stop 2>/dev/null
    rm -rf $RPM_INSTALL_PREFIX/var/livekit/log/*  >/dev/null 2>&1 || true
    rm -rf $RPM_INSTALL_PREFIX/var/livekit/run/*  >/dev/null 2>&1 || true
    exit 0

