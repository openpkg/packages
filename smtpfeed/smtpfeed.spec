##
##  smtpfeed.spec -- OpenPKG RPM Specification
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
Name:         smtpfeed
Summary:      LMTP Mailer for Mass Delivery via SMTP
URL:          http://www.kyoto.wide.ad.jp/smtpfeed/
Vendor:       Motonori Nakamura
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Mail
License:      GPL
Version:      1.18
Release:      20040706

#   package options
%option       with_fsl yes

#   list of sources
Source0:      ftp://ftp.kyoto.wide.ad.jp/pub/mail/smtpfeed/smtpfeed-%{version}.tar.gz
Source1:      smtpfeedd.tar.gz
Source2:      rc.smtpfeed
Source3:      fsl.smtpfeed

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl >= 1.2.0
PreReq:       fsl >= 1.2.0
%endif
AutoReq:      no
AutoReqProv:  no

%description
    SMTPfeed is an SMTP delivery agent which is called by an
    LMTP-speaking MTA (like Sendmail). It improves time required to
    complete delivery a message to huge number of recipients. SMTPfeed
    is effective for delivery of large mailing lists.

%track
    prog smtpfeed = {
        comment   = "thl: master site down and only known mirror is netsw!"
        version   = %{version}
        url       = ftp://ftp.kyoto.wide.ad.jp/pub/mail/smtpfeed/
        regex     = smtpfeed-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %{l_shtool} subst \
        -e 's;5\.8*;5.[89]* | 5.10*;g' \
        smtpfeed-%{version}/configure

%build
    #   build SMTPfeed
    ( cd smtpfeed-%{version}
      %{l_shtool} subst \
          -e 's;smtpfeed 1.[0-9]*;smtpfeed %{version};' \
          version.c
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags}" \
      LDFLAGS="%{l_ldflags} %{l_fsl_ldflags}" \
      LIBS="%{l_fsl_libs}" \
      ./configure \
          --prefix=%{l_prefix}
      %{l_make} %{l_mflags -O}
    ) || exit $?

    #   build smtpfeed daemon
    ( cd smtpfeedd
      CC="%{l_cc}" \
      LDFLAGS="%{l_fsl_ldflags}" \
      LIBS="%{l_fsl_libs}" \
      ./configure
      %{l_make} %{l_mflags}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man8 \
        $RPM_BUILD_ROOT%{l_prefix}/var/smtpfeed
    ( cd smtpfeed-%{version}
      %{l_shtool} install -c -s -m 755 \
          smtpfeed $RPM_BUILD_ROOT%{l_prefix}/sbin/
      %{l_shtool} install -c -m 644 \
          smtpfeed.8 $RPM_BUILD_ROOT%{l_prefix}/man/man8/
    ) || exit $?
    %{l_shtool} install -c -s -m 755 \
        smtpfeedd/smtpfeedd $RPM_BUILD_ROOT%{l_prefix}/sbin/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.smtpfeed} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install OSSP fsl configuration
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/fsl
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE fsl.smtpfeed} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/etc/fsl' \
        '%config %{l_prefix}/etc/fsl/fsl.smtpfeed'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} smtpfeed status 2>/dev/null`
    [ ".$smtpfeed_active" = .yes ] && %{l_rc} smtpfeed restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} smtpfeed stop 2>/dev/null
    rm -f $RPM_INSTALL_PREFIX/var/smtpfeed/smtpfeed.log* >/dev/null 2>&1 || true
    exit 0

