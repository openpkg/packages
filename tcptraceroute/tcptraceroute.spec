##
##  tcptraceroute.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
%define       V_dist 1.5beta7
%define       V_opkg 1.5b7

#   package information
Name:         tcptraceroute
Summary:      Traceroute Using TCP Packets
URL:          http://michael.toren.net/code/tcptraceroute/
Vendor:       Michael C. Toren
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Mapping
License:      GPL
Version:      %{V_opkg}
Release:      20061013

#   list of sources
Source0:      http://michael.toren.net/code/tcptraceroute/tcptraceroute-%{V_dist}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040701, gcc
PreReq:       OpenPKG, openpkg >= 20040701
BuildPreReq:  libpcap, libnet >= 1.1.2
PreReq:       libpcap, libnet >= 1.1.2
AutoReq:      no
AutoReqProv:  no

%description
    The widespread use of firewalls on the modern Internet, many of the
    packets that traceroute(8) sends out end up being filtered, making
    it impossible to completely trace the path to the destination.
    However, in many cases, these firewalls will permit inbound TCP
    packets to specific ports that hosts sitting behind the firewall are
    listening for connections on. By sending out TCP SYN packets instead
    of UDP or ICMP ECHO packets, tcptraceroute is able to bypass the
    most common firewall filters.

%track
    prog tcptraceroute = {
        version   = %{V_dist}
        url       = http://michael.toren.net/code/tcptraceroute/
        regex     = tcptraceroute-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n tcptraceroute-%{V_dist}

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        tcptraceroute $RPM_BUILD_ROOT%{l_prefix}/sbin/
    %{l_shtool} install -c -m 644 \
        tcptraceroute.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(4711,%{l_susr},%{l_mgrp}) %{l_prefix}/sbin/tcptraceroute'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

