##
##  tile38.spec -- OpenPKG RPM Package Specification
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
%define       V_tile38_base  1.10.0
%define       V_tile38_snap  20171225

#   package information
Name:         tile38
Summary:      Geolocation Storage Engine
URL:          https://github.com/tidwall/tile38
Vendor:       Josh Baker
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      MIT
Version:      %{V_tile38_base}.%{V_tile38_snap}
Release:      20171225

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/tile38/tile38-%{V_tile38_snap}.tar.xz
Source1:      rc.tile38

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Tile38 is an in-memory geolocation data store, spatial index, and
    realtime geofence. It supports a variety of object types including
    lat/lon points, bounding boxes, XYZ tiles, Geohashes, and GeoJSON.

%track
    prog tile38:base = {
        version   = %{V_tile38_base}
        url       = https://github.com/tidwall/tile38/releases
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
    }
    prog tile38:snap = {
        version   = %{V_tile38_snap}
        url       = http://download.openpkg.org/components/versioned/tile38/
        regex     = tile38-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n tile38

%build
    #   build program
    export GOPATH=`pwd`
    cd $GOPATH/src/github.com/tidwall/tile38
    go build -x -o tile38-cli cmd/tile38-cli/*.go
    go build -x -o tile38-server cmd/tile38-server/*.go

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/var/tile38/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/tile38/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/tile38/db

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/tidwall/tile38/tile38-cli \
        $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        src/github.com/tidwall/tile38/tile38-server \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.tile38} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/tile38/*'

%files -f files

%clean

%post
    if [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} tile38 status 2>/dev/null`
        [ ".$tile38_active" = .yes ] && %{l_rc} tile38 restart
    fi
    exit 0

%preun
    if [ $1 -eq 0 ]; then
        #   before erase, stop service and remove log files
        %{l_rc} tile38 stop 2>/dev/null
        rm -rf $RPM_INSTALL_PREFIX/var/tile38/log/* >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/tile38/run/* >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/tile38/db/*  >/dev/null 2>&1 || true
    fi
    exit 0

