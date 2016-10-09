##
##  dex.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_dex_base 0.6.1
%define       V_dex_snap 20161009

#   package information
Name:         dex
Summary:      OpenID/OAUTH2 Provider
URL:          https://github.com/coreos/dex
Vendor:       CoreOS
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Network
License:      Apache
Version:      %{V_dex_base}
Release:      20161009

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/dex/dex-%{V_dex_snap}.tar.xz
Source1:      rc.dex
Source2:      dex-setup.sh
Source3:      dex.txt
Patch0:       dex.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101, postgresql, openssl

%description
    DEX is a federated identity management service. It provides OpenID
    Connect (OIDC) and OAuth 2.0 to users, and can proxy to multiple
    remote identity providers (IdP) to drive actual authentication, as
    well as managing local username/password credentials.

%track
    prog dex:release = {
        version   = %{V_dex_base}
        url       = https://github.com/coreos/dex/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog dex:snapshot = {
        version   = %{V_dex_snap}
        url       = http://download.openpkg.org/components/versioned/dex/
        regex     = dex-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n dex
    %patch -p0

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/coreos/dex
    for cmd in dex-worker dex-overlord dexctl; do
        go build -x -ldflags "-X main.version=%{V_dex_base}" -o bin/$cmd cmd/$cmd/*
    done

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/dex \
        $RPM_BUILD_ROOT%{l_prefix}/var/dex/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/dex/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/dex/db

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/coreos/dex/bin/dex-worker \
        src/github.com/coreos/dex/bin/dex-overlord \
        src/github.com/coreos/dex/bin/dexctl \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/

    #   install setup script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE dex-setup.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/dex-setup

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.dex} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install default configuration
    cp -rp src/github.com/coreos/dex/static/email \
        $RPM_BUILD_ROOT%{l_prefix}/etc/dex/dex-email.d
    cp -rp src/github.com/coreos/dex/static/html \
        $RPM_BUILD_ROOT%{l_prefix}/etc/dex/dex-html.d
    for name in `grep "^<file" %{SOURCE dex.txt} | sed -e 's;^.*name=";;' -e 's;".*$;;'`; do
        (echo ""; cat %{SOURCE dex.txt}; echo "") |\
            sed -e "1,/^<file name=\"$name\">/d" -e "/<\/file>/,\$d" >$name
        %{l_shtool} install -c -m 644 %{l_value -s -a} \
            $name $RPM_BUILD_ROOT%{l_prefix}/etc/dex/
    done

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/dex/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/etc/dex' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/dex/*'

%files -f files

%clean

%post
    if [ $1 -eq 1 ]; then
        #   on initial installation, give hints about next steps
        ( echo "1. To complete this installation of DEX please start PostgreSQL and"
          echo "   initialize the DEX database like this:"
          echo "     \$ $RPM_INSTALL_PREFIX/bin/openpkg rc postgresql start"
          echo "     \$ $RPM_INSTALL_PREFIX/sbin/dex-setup install"
          echo "   This will create a database named 'dex' in the RDBMS"
          echo "   with the owner 'dex' and password 'dex'."
          echo "2. Now start DEX and configure the initial connectors:"
          echo "     \$ $RPM_INSTALL_PREFIX/bin/openpkg rc dex start"
          echo "     \$ . $RPM_INSTALL_PREFIX/etc/dex/dex-config.sh"
          echo "     \$ $RPM_INSTALL_PREFIX/sbin/dexctl \\%{l_nil}"
          echo "       --db-url=\"\$DEX_COMMON_DB_URL\" \\%{l_nil}"
          echo "       set-connector-configs \\%{l_nil}"
          echo "       $RPM_INSTALL_PREFIX/etc/dex/dex-connectors.json"
          echo "3. Finally, you can access DEX unter the base URL:"
          echo "     http://127.0.0.1:5556/"
        ) | %{l_rpmtool} msg -b -t notice
    elif [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} dex status 2>/dev/null`
        [ ".$dex_active" = .yes ] && %{l_rc} dex restart
    fi
    exit 0

%preun
    if [ $1 -eq 0 ]; then
        #   stop service
        %{l_rc} dex stop 2>/dev/null

        #   remove database
        $RPM_INSTALL_PREFIX/sbin/dex-setup uninstall >/dev/null 2>&1 || true

        #   remove run-time files
        rm -f  $RPM_INSTALL_PREFIX/var/dex/log/* >/dev/null 2>&1 || true
        rm -f  $RPM_INSTALL_PREFIX/var/dex/run/* >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/dex/db/*  >/dev/null 2>&1 || true
    fi
    exit 0

