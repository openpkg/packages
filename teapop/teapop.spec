##
##  teapop.spec -- OpenPKG RPM Specification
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

#   package information
Name:         teapop
Summary:      Teapop POP3-Server
URL:          http://www.toontown.org/teapop/
Vendor:       ToonTown Consulting
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Mail
License:      BSD
Version:      0.3.8
Release:      20040727

#   package options
%option       with_fsl yes

#   list of sources
Source0:      ftp://ftp.toontown.org/pub/teapop/teapop-%{version}.tar.gz
Source1:      rc.teapop
Source2:      fsl.teapop

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, make
PreReq:       OpenPKG, openpkg >= 20040130
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl >= 1.0.6
PreReq:       fsl >= 1.0.6
%endif
AutoReq:      no
AutoReqProv:  no
Provides:     POP
Conflicts:    qpopper

%description
    Teapop is an RFC1939 and RFC2449 compliant POP3-server, which is
    quickly gaining world-wide recognition. With its flexible virtual
    domain support, Teapop distinguishes itself from other POP3-servers.

%track
    prog teapop = {
        version   = %{version}
        url       = ftp://ftp.toontown.org/pub/teapop/
        regex     = teapop-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    #   Disabling check for PID file directory since it will be created later
    #   during %install
    %{l_shtool} subst \
        -e 's;^elif test -d \$pop_piddir\; then$;elif true\; then;' \
        config/configure

    #   removing LOG_NDELAY in openlog(3) call which prevents fsl from logging.
    #   Since we don't operate teapop in a chroot environment this shouldn't be
    #   an issue.
    %{l_shtool} subst \
        -e 's; | LOG_NDELAY;;' \
        teapop/teapop.c

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags} %{l_cppflags}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags} %{l_fsl_ldflags}" \
    LIBS="%{l_fsl_libs}" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/teapop \
        --libexecdir=%{l_prefix}/sbin \
        --localstatedir=%{l_prefix}/var/teapop \
        --enable-piddir=%{l_prefix}/var/teapop \
        --enable-homespool=.mail/inbox \
        --disable-vpop
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT

    #   installing Teapop
    DESTDIR="$RPM_BUILD_ROOT" %{l_make} %{l_mflags} install

    #   creating run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.teapop} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install OSSP fsl configuration
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/fsl
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE fsl.teapop} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/

    #   stripping installation
    rm -f $RPM_BUILD_ROOT%{l_prefix}/sbin/cronpopauth.pl \
        >/dev/null 2>&1 || true

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/etc/fsl' \
        '%config %{l_prefix}/etc/fsl/fsl.teapop' \
        '%config %attr(0600,%{l_susr},%{l_mgrp}) %{l_prefix}/etc/teapop/*' \
        '%dir %attr(0755,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/teapop'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

