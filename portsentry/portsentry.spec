##
##  portsentry.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2001 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2001 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2001 Ralf S. Engelschall <rse@engelschall.com>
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
Name:         portsentry
Summary:      Port Scanning Detection Daemon
URL:          http://www.psionic.com/abacus/portsentry/
Vendor:       Psionic Software, Inc
Packager:     The OpenPKG Project
Distribution: OpenPKG [EXP]
Group:        Security
License:      Open Source
Version:      1.1
Release:      20011122.0

#   list of sources
Source0:      http://www.psionic.com/tools/portsentry-%{version}.tar.gz
Source1:      rc.portsentry

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 0.9-20011025.0
PreReq:       OpenPKG, openpkg >= 0.9-20011025.0
AutoReq:      no
AutoReqProv:  no

%description
    Portsentry is a program designed to detect and respond to port scans
    against a target host in real-time. It runs as a daemon and listens
    to a wide range of spare sockets in order to detect port scans.

%prep
    %setup -q 

%build
    %{l_rpmtool} subst \
        's;^\(.*CONFIG_FILE.*"\)[^"]*\("\);%{l_prefix}/etc/portsentry/portsentry.conf;' \
        's;^\(.*WRAPPER_HOSTS_DENY.*"\)[^"]*\("\);%{l_prefix}/etc/portsentry/portsentry.deny;' \
        -- portsentry_conf.h
    %{l_rpmtool} subst \
        's;/usr/local/psionic/portsentry/;%{l_prefix}/etc/portsentry/;g' \
        -- portsentry.conf
    case "%{l_target}" in
        *-freebsd* ) os="freebsd" ;;
        *-solaris* ) os="solaris" ;;
        *-linux*   ) os="linux"   ;;
    esac
    %{l_make} %{l_mflags -O} \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}" \
        $os

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/portsentry \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -s -m 755 \
        portsentry $RPM_BUILD_ROOT%{l_prefix}/sbin/
    %{l_shtool} install -c -m 644 \
        portsentry.conf $RPM_BUILD_ROOT%{l_prefix}/etc/portsentry/
    %{l_shtool} install -c -m 644 \
        portsentry.ignore $RPM_BUILD_ROOT%{l_prefix}/etc/portsentry/
    %{l_shtool} install -c -m 644 \
        /dev/null $RPM_BUILD_ROOT%{l_prefix}/etc/portsentry/portsentry.history
    %{l_shtool} install -c -m 644 \
        /dev/null $RPM_BUILD_ROOT%{l_prefix}/etc/portsentry/portsentry.blocked
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        %{SOURCE rc.portsentry} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

