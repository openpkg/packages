##
##  boa.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
Name:         boa
Summary:      Small HTTP Server
URL:          http://www.boa.org/
Vendor:       P. Phillips, L. Doolittle, J. Nelson
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Web
License:      GPL
Version:      0.94.14rc20
Release:      20050217

#   list of sources
Source0:      http://www.boa.org/boa-%{version}.tar.gz
Source1:      boa.conf
Source2:      boa.mime
Source3:      rc.boa
Patch0:       boa.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    Boa is a single-tasking HTTP server. That means that unlike
    traditional web servers, it does not fork for each incoming
    connection, nor does it fork many copies of itself to handle
    multiple connections. It internally multiplexes all of the ongoing
    HTTP connections, and forks only for CGI programs, automatic
    directory generation, and automatic file gunzipping. The primary
    design goals of Boa are speed and security.

%track
    prog boa = {
        version   = %{version}
        url       = http://www.boa.org/
        regex     = boa-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e 's;/etc/boa;%{l_prefix}/etc/boa;' \
        -e 's;/etc/mime.types;%{l_prefix}/etc/boa/mime.types;' \
        -e 's;/bin:/usr/bin:/usr/local/bin;/bin:/usr/bin:%{l_prefix}/bin;' \
        src/defines.h

%build
    #   build program
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --enable-access-control
    %{l_make} %{l_mflags -O}

%install
    #   create installation hierarchy
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man8 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/boa \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/boa \
        $RPM_BUILD_ROOT%{l_prefix}/var/boa

    #   install program
    %{l_shtool} install -c -s -m 755 \
        src/boa $RPM_BUILD_ROOT%{l_prefix}/sbin/
    %{l_shtool} install -c -s -m 755 \
        src/boa_indexer $RPM_BUILD_ROOT%{l_prefix}/libexec/boa/

    #   install manual page
    %{l_shtool} install -c -m 644 \
        docs/boa.8 $RPM_BUILD_ROOT%{l_prefix}/man/man8/

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE boa.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/boa/
    %{l_shtool} install -c -m 644 \
        %{SOURCE boa.mime} $RPM_BUILD_ROOT%{l_prefix}/etc/boa/mime.types

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.boa} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/boa/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/boa'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} boa status 2>/dev/null`
    [ ".$boa_active" = .yes ] && %{l_rc} boa restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} boa stop 2>/dev/null
    rm -rf $RPM_INSTALL_PREFIX/var/boa/* >/dev/null 2>&1 || true
    exit 0

