##
##  honeyd.spec -- OpenPKG RPM Specification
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

#   package information
Name:         honeyd
Summary:      Creates a Virtual Host on Network
URL:          http://www.citi.umich.edu/u/provos/honeyd/
Vendor:       Niels Provos
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Security
License:      BSD
Version:      0.6a
Release:      20030924

#   package options
%option       with_fsl  yes

#   list of sources
Source0:      http://niels.xtdnet.nl/honeyd/honeyd-%{version}.tar.gz
Source1:      rc.honeyd
Source2:      honeyd.conf
Source3:      honeyd.service
Source4:      fsl.honeyd
Source5:      cdefs.h
Source6:      setenv.h
Source7:      setenv.c
Patch0:       honeyd.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030718
PreReq:       OpenPKG, openpkg >= 20030718
BuildPreReq:  libdnet, libpcap, libevent
PreReq:       libdnet, libpcap, libevent
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl >= 1.2.0
PreReq:       fsl >= 1.2.0
%endif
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
    also possible to proxy it to another machine. The package arpd will
    most certainly be useful as well, although it is not a technical
    requirement for this package.

%prep
    %setup -q
    %patch -p1
    cp -f %{SOURCE setenv.c} .
    cp -f %{SOURCE setenv.h} .
    cp -f %{SOURCE cdefs.h} .
    %{l_shtool} subst -e \
        's;AF_LOCAL;AF_UNIX;g' \
        command.c \
        honeyd_overload.c

%build
    %{l_shtool} subst \
        -e 's;/var/run/honeyd.pid;%{l_prefix}/var/honeyd/honeyd.pid;' \
        honeyd.h
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags} -DREPLACE_GETOPT" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-libdnet=%{l_prefix} \
        --with-libpcap=%{l_prefix} \
        --with-libevent=%{l_prefix}
    %{l_shtool} subst \
        -e "s;^\\(honeyd_LDADD.*\\)$;\\1 %{l_fsl_ldflags} %{l_fsl_libs};" \
        Makefile
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/honeyd \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man8 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/honeyd \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/honeyd \
        $RPM_BUILD_ROOT%{l_prefix}/share/honeyd \
        $RPM_BUILD_ROOT%{l_prefix}/var/honeyd

    #   install files
    %{l_shtool} install -c -s -m 755 \
        honeyd $RPM_BUILD_ROOT%{l_prefix}/sbin/
    %{l_shtool} install -c -m 755 \
        libhoneyd.so $RPM_BUILD_ROOT%{l_prefix}/lib/honeyd/
    %{l_shtool} install -c -m 644 \
        honeyd.8 $RPM_BUILD_ROOT%{l_prefix}/man/man8/
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE honeyd.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/honeyd/
    %{l_shtool} install -c -m 644 \
        nmap.assoc nmap.prints xprobe2.conf \
        $RPM_BUILD_ROOT%{l_prefix}/share/honeyd/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE honeyd.service} \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/honeyd/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.honeyd} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install OSSP fsl configuration
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/fsl
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE fsl.honeyd} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/etc/fsl' \
        '%config %{l_prefix}/etc/fsl/fsl.honeyd' \
        '%config %{l_prefix}/etc/honeyd/honeyd.conf' \
        '%config %{l_prefix}/libexec/honeyd/honeyd.service'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%pre
    #   before upgrade, save status and stop service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} honeyd status 2>/dev/null | tee %{l_tmpfile}`
    %{l_rc} honeyd stop 2>/dev/null
    exit 0

%post
    if [ $1 -eq 2 ]; then
        #   after upgrade, restore status
        eval `cat %{l_tmpfile}`; rm -f %{l_tmpfile}
        [ ".$honeyd_active" = .yes ] && %{l_rc} honeyd start
    fi
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} honeyd stop 2>/dev/null
    exit 0

