##
##  piknik.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2024 OpenPKG Project <http://openpkg.org/>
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
%define       V_opkg  0.10.1
%define       V_dist  20210223

#   package information
Name:         piknik
Summary:      Network Copy & Paste Utility
URL:          https://github.com/jedisct1/piknik
Vendor:       Frank Denis
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      ISC
Version:      %{V_opkg}.%{V_dist}
Release:      20210223

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/piknik/piknik-%{V_dist}.tar.xz
Source1:      rc.piknik

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Piknik seamlessly and securely transfers URLs, code snippets,
    documents, virtually anything between arbitrary hosts. No SSH
    needed, and hosts can sit behind NAT gateways, on different
    networks.

%track
    prog piknik:release = {
        version   = %{V_opkg}
        url       = https://github.com/jedisct1/piknik/releases
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
    }
    prog piknik:snapshot = {
        version   = %{V_dist}
        url       = http://download.openpkg.org/components/versioned/piknik/
        regex     = piknik-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n piknik

%build
    #   build program
    export GOPATH=`pwd`
    cd $GOPATH/src/github.com/jedisct1/piknik
    go build -v -o piknik .

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/piknik \
        $RPM_BUILD_ROOT%{l_prefix}/var/piknik/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/piknik/run

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/jedisct1/piknik/piknik \
        $RPM_BUILD_ROOT%{l_prefix}/bin/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.piknik} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/piknik/*'

%files -f files

%clean

%post
    if [ $1 -eq 1 ]; then
        #   on initial installation, create database and certs/keys
        echo "Generating Server Configuration" | %{l_rpmtool} msg -b -t notice
        $RPM_INSTALL_PREFIX/bin/piknik -genkeys | \
            sed -e '1,/Configuration for a server/d' \
                -e '/Hybrid configuration/,$d' \
                -e 's;0.0.0.0;127.0.0.1;' \
                >$RPM_INSTALL_PREFIX/etc/piknik/piknik.toml
        chown %{l_rusr}:%{l_rgrp} $RPM_INSTALL_PREFIX/etc/piknik/piknik.toml
        chmod 644 $RPM_INSTALL_PREFIX/etc/piknik/piknik.toml
    elif [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} piknik status 2>/dev/null`
        [ ".$piknik_active" = .yes ] && %{l_rc} piknik restart
    fi
    exit 0

%preun
    #   before erase, stop service and remove log files
    if [ $1 -eq 0 ]; then
        %{l_rc} piknik stop 2>/dev/null
        rm -f  $RPM_INSTALL_PREFIX/etc/piknik/*.toml   >/dev/null 2>&1 || true
        rm -f  $RPM_INSTALL_PREFIX/var/cockroach/log/* >/dev/null 2>&1 || true
        rm -f  $RPM_INSTALL_PREFIX/var/cockroach/run/* >/dev/null 2>&1 || true
    fi
    exit 0

