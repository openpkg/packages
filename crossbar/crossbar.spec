##
##  crossbar.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2023 OpenPKG Project <http://openpkg.org/>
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
%define       V_crossbar_base  19.2.1
%define       V_crossbar_snap  20190310

#   package information
Name:         crossbar
Summary:      Unified Application Router for WAMP
URL:          http://crossbar.io/
Vendor:       Tavendo GmbH
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      AGPL
Version:      %{V_crossbar_base}.%{V_crossbar_snap}
Release:      20190310

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/crossbar/crossbar-%{V_crossbar_snap}.tar.xz
Source1:      crossbar.json
Source2:      rc.crossbar

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, config
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  python, python-setup
PreReq:       python, python-setup

%description
    Crossbar.io is a unified application router (broker and dealer) for
    the Web Application Messaging Protocol (WAMP).

%track
    prog crossbar:base = {
        version   = %{V_crossbar_base}
        url       = https://github.com/crossbario/crossbar/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog crossbar:snap = {
        version   = %{V_crossbar_snap}
        url       = http://download.openpkg.org/components/versioned/crossbar/
        regex     = crossbar-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n crossbar

%build

%install
    #   build and install program
    export HOME=`pwd`
    %{l_prefix}/bin/python -m pip \
        install \
        --root=$RPM_BUILD_ROOT \
        --prefix=%{l_prefix} \
        --isolated \
        --ignore-installed \
        --no-warn-script-location \
        *

    #   remove problematic files
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/python*/site-packages/setuptools/command/launcher\ manifest.xml
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/python*/site-packages/setuptools/script\ \(dev\).tmpl

    #   install default configuration
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/crossbar
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE crossbar.json} $RPM_BUILD_ROOT%{l_prefix}/etc/crossbar/

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.crossbar} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   create runtime directories
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/share/crossbar \
        $RPM_BUILD_ROOT%{l_prefix}/var/crossbar/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/crossbar/run

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/crossbar/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/crossbar'

%files -f files

%clean

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} crossbar status 2>/dev/null`
    [ ".$crossbar_active" = .yes ] && %{l_rc} crossbar restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} crossbar stop 2>/dev/null
    rm -f $RPM_INSTALL_PREFIX/var/crossbar/log/* >/dev/null 2>&1 || true
    rm -f $RPM_INSTALL_PREFIX/var/crossbar/run/* >/dev/null 2>&1 || true
    exit 0

