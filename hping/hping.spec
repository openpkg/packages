##
##  hping.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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
%define       V_opkg 2.0.0rc2
%define       V_dst  2.0.0-rc2
%define       V_src  2-rc2

#   package information
Name:         hping
Summary:      Send (almost) arbitrary TCP/IP packets to network hosts
URL:          http://www.hping.org/
Vendor:       Salvatore Sanfilippo
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Network
License:      GPL
Version:      %{V_opkg}
Release:      20040203

#   list of sources
Source0:      http://www.hping.org/hping%{V_dst}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, libpcap
PreReq:       OpenPKG, openpkg >= 20040130, libpcap
AutoReq:      no
AutoReqProv:  no

%description
    hping is a network tool able to send custom TCP/IP packets and to
    display target replies like the ping program does with ICMP replies.
    hping handles fragmentation, arbitrary packets body and size and can
    be used to transfer files encapsulated in supported protocols.

%track
    prog hping = {
        version   = 2.0.0-rc2
        url       = http://www.hping.org/download.html
        regex     = hping(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n hping%{V_src}
    %{l_shtool} subst \
        -e 's;\^$PCAP\^;^PCAP=%{l_ldflags} -lpcap^;' \
        -e 's;\^$PCAP_INCLUDE\^;^%{l_cppflags}^;' \
        -s 's;INSTALL_MANPATH;%{l_prefix}/man;' \
        configure

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O} %{l_cppflags}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --force-libpcap
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man8
    %{l_shtool} install -c -s -m 700 \
        hping2 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/
    ln -s hping2 $RPM_BUILD_ROOT%{l_prefix}/sbin/hping
    %{l_shtool} install -c -m 644 \
        docs/hping2.8 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man8/
    ln -s hping2.8 $RPM_BUILD_ROOT%{l_prefix}/man/man8/hping.8
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} \
        '%attr(0700,%{l_susr},%{l_mgrp}) %{l_prefix}/sbin/hping2'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

