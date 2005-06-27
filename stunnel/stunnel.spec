##
##  stunnel.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2005 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         stunnel
Summary:      SSL/TLS Tunneling Tool
URL:          http://www.stunnel.org/
Vendor:       Michal Trojnara
Packager:     OpenPKG
Distribution: OpenPKG
Class:        BASE
Group:        Network
License:      GPL
Version:      4.10
Release:      20050627

#   package options
%option       with_fsl  yes

#   list of sources
Source0:      http://www.stunnel.org/download/stunnel/src/stunnel-%{version}.tar.gz
Source1:      stunnel.pem
Source2:      rc.stunnel
Source3:      fsl.stunnel
Source4:      stunnel.conf
Patch0:       stunnel.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, make
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  openssl
PreReq:       openssl
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl >= 1.2.0
PreReq:       fsl >= 1.2.0
%endif
AutoReq:      no
AutoReqProv:  no

%description
    The Stunnel program is designed to work as SSL encryption wrapper
    between remote client and local (inetd-startable) or remote server.
    The concept is that having non-SSL aware daemons running on your
    system you can easily setup them to communicate with clients over
    secure SSL channel. Stunnel can be used to add SSL functionality
    to commonly used inetd daemons like POP-2, POP-3 and IMAP servers
    without any changes in the programs' code.

%track
    prog stunnel = {
        version   = %{version}
        url       = http://www.stunnel.org/download/stunnel/src/
        regex     = stunnel-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    #   FIXME: disable Pthread usage to workaround segfaults
    #   at configure time under at least FreeBSD 5.2
    echo "ac_cv_header_pthread_h=no" >config.cache
    %{l_shtool} subst \
        -e 's;-lpthread;-lnotexisting;g' \
        configure
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    LDFLAGS="%{l_fsl_ldflags}" \
    LIBS="%{l_fsl_libs}" \
    ./configure \
        --cache-file=./config.cache \
        --prefix=%{l_prefix} \
        --with-ssl=%{l_prefix} \
        --disable-shared
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/stunnel
    %{l_shtool} subst \
        -e 's;uname | grep SunOS;false;g' \
        tools/Makefile
    %{l_make} %{l_mflags} install prefix=$RPM_BUILD_ROOT%{l_prefix} </dev/null
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man8/stunnel.*.8
    rm -f $RPM_BUILD_ROOT%{l_prefix}/etc/stunnel/stunnel.conf-sample
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE stunnel.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/stunnel/
    %{l_shtool} install -c -m 600 \
        %{SOURCE stunnel.pem} $RPM_BUILD_ROOT%{l_prefix}/etc/stunnel/
    strip $RPM_BUILD_ROOT%{l_prefix}/sbin/* >/dev/null 2>&1 || true

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.stunnel} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install OSSP fsl configuration
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE fsl.stunnel} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/etc/fsl' \
        '%config %{l_prefix}/etc/stunnel/stunnel.*' \
        '%config %{l_prefix}/etc/fsl/fsl.stunnel' \
        '%attr(755,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/stunnel'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

