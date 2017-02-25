##
##  crossbar.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg 16.10.1
%define       V_dist 16.10.1

#   package information
Name:         crossbar
Summary:      Unified Application Router for WAMP
URL:          http://crossbar.io/
Vendor:       Tavendo GmbH
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      AGPL
Version:      %{V_opkg}
Release:      20170218

#   list of sources
Source0:      https://github.com/crossbario/crossbar/archive/v%{V_dist}.tar.gz
Source1:      crossbar.json
Source2:      rc.crossbar
Patch0:       crossbar.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, config
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  python-net, python-setup, python-text, python-util, python-sys, python-yaml
PreReq:       python-net, python-setup, python-text, python-util, python-sys, python-yaml
BuildPreReq:  python-crypto, python-ds, python-xml, python-json, python-gfx, python-parse
PreReq:       python-crypto, python-ds, python-xml, python-json, python-gfx, python-parse
BuildPreReq:  python-db, python-db::with_lmdb = yes
PreReq:       python-db, python-db::with_lmdb = yes

%description
    Crossbar.io is a unified application router (broker and dealer) for
    the Web Application Messaging Protocol (WAMP).

%track
    prog crossbar = {
        version   = %{V_dist}
        url       = https://github.com/crossbario/crossbar/releases
        regex     = v(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n crossbar-%{V_dist}
    %patch -p0

%build

%install
    #   build and install program
    %{l_prefix}/bin/python setup.py install \
        --root=$RPM_BUILD_ROOT \
        --prefix=%{l_prefix}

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

