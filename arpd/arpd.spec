##
##  arpd.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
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

#   FIXME: On FreeBSD arpd is not starting
#   FIXME: Log is not written
#   FIXME: MSvB: Logging problem is possibly fixed by recent fsl additions

#   package information
Name:         arpd
Summary:      Address Resolution Protocol (ARP) Reply Daemon
URL:          http://www.citi.umich.edu/u/provos/honeyd/
Vendor:       Niels Provos, Dug Song
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Network
License:      GNU
Version:      0.2
Release:      20030714

#   package options
%option       with_fsl  yes

#   list of sources
Source0:      http://www.citi.umich.edu/u/provos/honeyd/arpd-%{version}.tar.gz
Source1:      rc.arpd
Source2:      fsl.arpd
Patch0:       arpd.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030710, gcc
PreReq:       OpenPKG, openpkg >= 20030710
BuildPreReq:  libdnet, libpcap, libevent
PreReq:       libdnet, libpcap, libevent
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl >= 1.2.0
PreReq:       fsl >= 1.2.0
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Arpd is an Address Resolution Protocol (ARP) daemon which replies to
    any ARP request for an IP address matching the specified destination
    network with the hardware MAC address of the own interface, but only
    after determining if another host already claims it. Any IP address
    claimed by arpd is eventually forgotten after a period of inactivity
    or after a hard timeout, and is relinquished if the real owner shows
    up. This enables a single host to claim all unassigned addresses on
    a LAN for network monitoring or simulation.

%prep
    %setup -q -n arpd
    %patch -p0
    %{l_shtool} subst \
        -e 's;LIBS=$DNETLIB;LIBS="$LIBS $DNETLIB";' \
        -e 's;CFLAGS=$DNETINC;CFLAGS="$CFLAGS $DNETINC";' \
        configure

%build
    %{l_shtool} subst \
        -e 's;/var/run/arpd.pid;%{l_prefix}/var/arpd/arpd.pid;' \
        arpd.c arpd.8
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags} %{l_fsl_ldflags}" \
    LIBS="%{l_fsl_libs}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-libdnet=%{l_prefix} \
        --with-libpcap=%{l_prefix} \
        --with-libevent=%{l_prefix}
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man8 \
        $RPM_BUILD_ROOT%{l_prefix}/var/arpd
    %{l_shtool} install -c -s -m 755 \
        arpd $RPM_BUILD_ROOT%{l_prefix}/sbin/
    %{l_shtool} install -c -m 644 \
        arpd.8 $RPM_BUILD_ROOT%{l_prefix}/man/man8/
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        -e 's;@l_susr@;%{l_susr};g' \
        -e 's;@l_rusr@;%{l_rusr};g' \
        -e 's;@l_rgrp@;%{l_rgrp};g' \
        %{SOURCE rc.arpd} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install OSSP fsl configuration
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/fsl
    %{l_shtool} install -c -m 644 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        %{SOURCE fsl.arpd} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/etc/fsl' \
        '%attr(775,%{l_musr},%{l_rgrp}) %{l_prefix}/var/arpd' \
        '%config %{l_prefix}/etc/fsl/fsl.arpd'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

