##
##  pgweb.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2022 OpenPKG Project <http://openpkg.org/>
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
%define       V_pgweb_base 0.11.12
%define       V_pgweb_snap 20220706

#   package information
Name:         pgweb
Summary:      PostgreSQL Web Frontend
URL:          http://sosedoff.github.io/pgweb
Vendor:       Dan Sosedoff
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      MIT
Version:      %{V_pgweb_base}.%{V_pgweb_snap}
Release:      20220706

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/pgweb/pgweb-%{V_pgweb_snap}.tar.xz
Source1:      rc.pgweb

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, go
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Pgweb is a web-based database browser for PostgreSQL. Pgweb was
    created as an attempt to build very simple and portable application
    to work with local or remote PostgreSQL databases.

%track
    prog pgweb:release = {
        version   = %{V_pgweb_base}
        url       = https://github.com/sosedoff/pgweb/releases
        regex     = (__VER__)\.tar\.gz
    }
    prog pgweb:snapshot = {
        version   = %{V_pgweb_snap}
        url       = http://download.openpkg.org/components/versioned/pgweb/
        regex     = pgweb-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n pgweb

%build
    #   build program
    export GOPATH=`pwd`
    cd src/github.com/sosedoff/pgweb
    go build -v .

%install
    #   create directory hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/var/pgweb/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/pgweb/run

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/github.com/sosedoff/pgweb/pgweb \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/pgweb

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.pgweb} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/pgweb/*'

%files -f files

%clean

%post
    if [ $1 -eq 1 ]; then
        ( echo "You can connect to PgWeb via the URL:"
          echo "    http://localhost:8081/"
        ) | %{l_rpmtool} msg -b -t info
    elif [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} pgweb status 2>/dev/null`
        [ ".$pgweb_active" = .yes ] && %{l_rc} pgweb restart
    fi
    exit 0

%preun
    #   before erase, stop service and remove log files
    if [ $1 -eq 0 ]; then
        %{l_rc} pgweb stop 2>/dev/null
        rm -f  $RPM_INSTALL_PREFIX/var/pgweb/log/* >/dev/null 2>&1 || true
        rm -f  $RPM_INSTALL_PREFIX/var/pgweb/run/* >/dev/null 2>&1 || true
    fi
    exit 0

