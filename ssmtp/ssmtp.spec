##
##  ssmtp.spec -- OpenPKG RPM Specification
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
Name:         ssmtp
Summary:      Simple SMTP MTA
URL:          ftp://metalab.unc.edu/pub/Linux/system/mail/mta/
Vendor:       Matt Ryan
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Mail
License:      GPL
Version:      2.48
Release:      20040207

#   package options
%option       with_fsl  yes

#   list of sources
Source0:      ftp://metalab.unc.edu/pub/Linux/system/mail/mta/ssmtp-%{version}.tar.gz
Source1:      ssmtp.conf
Source2:      rc.ssmtp
Source3:      fsl.ssmtp
Patch0:       ssmtp.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl >= 1.2.0
PreReq:       fsl >= 1.2.0
%endif
AutoReq:      no
AutoReqProv:  no
Provides:     MTA
Conflicts:    exim, postfix, sendmail

%description
    This is sSMTP, a program that replaces sendmail on workstations
    that should send their mail via the departmental mailhub from which
    they pick up their mail (via pop, imap, rsmtp, pop_fetch, NFS... or
    the like). This program accepts mail and sends it to the mailhub,
    optionally replacing the domain in the From: line with a different
    one.

%track
    prog ssmtp = {
        version   = %{version}
        url       = ftp://metalab.unc.edu/pub/Linux/system/mail/mta/
        regex     = ssmtp-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    rm -rf RCS
    %patch -p0
    rm -f config.cache

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    LDFLAGS="%{l_fsl_ldflags}" \
    LIBS="%{l_fsl_libs}" \
    ./configure \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags} \
        SSMTPCONFDIR="%{l_prefix}/etc/ssmtp" \
        CONFIGURATION_FILE="%{l_prefix}/etc/ssmtp/ssmtp.conf" \
        REVALIASES_FILE="%{l_prefix}/etc/ssmtp/ssmtp.revaliases"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/ssmtp \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/ssmtp \
        $RPM_BUILD_ROOT%{l_prefix}/man/man8 \
        $RPM_BUILD_ROOT%{l_prefix}/var/ssmtp
    %{l_shtool} install -c -s -m 755 \
        ssmtp $RPM_BUILD_ROOT%{l_prefix}/sbin/
    %{l_shtool} install -c -m 644 \
        -e 's;.B ssmtp;.B %{l_prefix}/sbin/ssmtp;' \
        -e 's;.B /usr/lib/sendmail;.B %{l_prefix}/sbin/sendmail;' \
        ssmtp.8 $RPM_BUILD_ROOT%{l_prefix}/man/man8/
    ln  $RPM_BUILD_ROOT%{l_prefix}/sbin/ssmtp \
        $RPM_BUILD_ROOT%{l_prefix}/sbin/sendmail
    ln  $RPM_BUILD_ROOT%{l_prefix}/man/man8/ssmtp.8 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man8/sendmail.8
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE ssmtp.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/ssmtp/
    %{l_shtool} install -c -m 644 revaliases \
        $RPM_BUILD_ROOT%{l_prefix}/etc/ssmtp/ssmtp.revaliases

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.ssmtp} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install OSSP fsl configuration
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/fsl
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE fsl.ssmtp} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/etc/fsl' \
        '%config %{l_prefix}/etc/fsl/fsl.ssmtp' \
        '%config %{l_prefix}/etc/ssmtp/ssmtp.conf'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

