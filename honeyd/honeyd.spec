##
##  honeyd.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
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

# FIXME: honeyd do not write a pid file

#   package information
Name:         honeyd
Summary:      Creates a Virtual Host on Network
URL:          http://www.citi.umich.edu/u/provos/honeyd/
Vendor:       Niels Provos
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Language
License:      BSD License
Version:      0.5
Release:      20030221

#   list of sources
Source0:      http://www.citi.umich.edu/u/provos/honeyd/honeyd-%{version}.tar.gz
Source1:      rc.honeyd
Source2:      honeyd.conf
Patch0:       honeyd.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030211, libdnet, libpcap, libevent
PreReq:       OpenPKG, openpkg >= 20030211
AutoReq:      no
AutoReqProv:  no

%description
    Honeyd is a small daemon that creates virtual hosts on a network.
    The hosts can be configured to run arbitrary services, and their
    TCP personality can be adapted so that they appear to be running
    certain versions of operating systems. Honeyd enables a single host
    to claim multiple addresses on a LAN for network simulation. It is
    possible to ping the virtual machines, or to traceroute them. Any
    type of service on the virtual machine can be simulated according to
    a simple configuration file. Instead of simulating a service, it is
    also possible to proxy it to another machine.

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-libdnet=%{l_prefix} \
        --with-libpcap=%{l_prefix} \
        --with-libevent=%{l_prefix} \
        --includedir=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT

    #   create filesystem hierachy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/honeyd \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man8 \
        $RPM_BUILD_ROOT%{l_prefix}/share/honeyd/scripts \
        $RPM_BUILD_ROOT%{l_prefix}/share/honeyd/base \
        $RPM_BUILD_ROOT%{l_prefix}/var/honeyd

    #   install files
    %{l_shtool} install -c -s -m 755 \
        honeyd $RPM_BUILD_ROOT%{l_prefix}/sbin
    %{l_shtool} install -c -m 644 \
        honeyd.8 $RPM_BUILD_ROOT%{l_prefix}/man/man8/

    %{l_shtool} install -c -m 644 \
        nmap.assoc $RPM_BUILD_ROOT%{l_prefix}/share/honeyd

    %{l_shtool} install -c -m 644 \
        nmap.prints $RPM_BUILD_ROOT%{l_prefix}/share/honeyd

    %{l_shtool} install -c -m 644 \
       xprobe2.conf $RPM_BUILD_ROOT%{l_prefix}/share/honeyd

    %{l_shtool} install -c -m 644 \
        scripts/router-telnet.pl $RPM_BUILD_ROOT%{l_prefix}/share/honeyd/scripts

    %{l_shtool} install -c -m 644 \
        scripts/test.sh $RPM_BUILD_ROOT%{l_prefix}/share/honeyd/scripts

    %{l_shtool} install -c -m 644 \
        scripts/web.sh $RPM_BUILD_ROOT%{l_prefix}/share/honeyd/scripts

    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
       %{SOURCE honeyd.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/honeyd/

    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        -e 's;@l_susr@;%{l_susr};g' \
       %{SOURCE rc.honeyd} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

