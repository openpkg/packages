##
##  tyk.spec -- OpenPKG RPM Package Specification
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
%define       V_tyk_base 2.3.10
%define       V_tyk_snap 20171018

#   package information
Name:         tyk
Summary:      API Gateway
URL:          http://tyk.io/
Vendor:       Tyk Technologies Ltd
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      MPL
Version:      %{V_tyk_base}
Release:      20171018

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/tyk/tyk-%{V_tyk_snap}.tar.xz
Source1:      rc.tyk
Source2:      tyk.conf

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101, redis

%description
    Tyk is a lightweight, open source API Gateway and enables you to
    control who accesses your API, when they access it and how they
    access it. Tyk will also record detailed analytics on how your users
    are interacting with your API and when things go wrong.

%track
    prog tyk:release = {
        version   = %{V_tyk_base}
        url       = https://github.com/TykTechnologies/tyk/releases
        regex     = (\d+\.\d+(?:\.\d+)*)\.tar\.gz
    }
    prog tyk:snapshot = {
        version   = %{V_tyk_snap}
        url       = http://download.openpkg.org/components/versioned/tyk/
        regex     = tyk-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n tyk

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/TykTechnologies/tyk
    %{l_shtool} subst -e 's;/etc/tyk/tyk\.conf;%{l_prefix}/etc/tyk/tyk.conf;g' main.go
    go build -x -o tyk

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/tyk \
        $RPM_BUILD_ROOT%{l_prefix}/share/tyk \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/tyk/apps \
        $RPM_BUILD_ROOT%{l_prefix}/var/tyk/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/tyk/run

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/TykTechnologies/tyk/tyk \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/tyk

    #   install program addons
    cp -rp \
        src/github.com/TykTechnologies/tyk/templates \
        src/github.com/TykTechnologies/tyk/middleware \
        src/github.com/TykTechnologies/tyk/policies \
        $RPM_BUILD_ROOT%{l_prefix}/etc/tyk/
    cp -rp \
        src/github.com/TykTechnologies/tyk/js \
        $RPM_BUILD_ROOT%{l_prefix}/share/tyk/

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE tyk.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/tyk/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.tyk} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/tyk/*' \
        '%config %{l_prefix}/etc/tyk/*/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/tyk/*'

%files -f files

%clean

%post
    if [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} tyk status 2>/dev/null`
        [ ".$tyk_active" = .yes ] && %{l_rc} tyk restart
    fi
    exit 0

%preun
    #   before erase, stop service and remove log files
    if [ $1 -eq 0 ]; then
        %{l_rc} tyk stop 2>/dev/null
        rm -f $RPM_INSTALL_PREFIX/var/tyk/log/* >/dev/null 2>&1 || true
        rm -f $RPM_INSTALL_PREFIX/var/tyk/run/* >/dev/null 2>&1 || true
    fi
    exit 0

