##
##  spamassassin.spec -- OpenPKG RPM Specification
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
Name:         spamassassin
Summary:      Mail Filter Identifying Spam
URL:          http://www.spamassassin.org/
Vendor:       Justin Mason
Packager:     The OpenPKG Project
Distribution: OpenPKG [PLUS]
Group:        Mail
License:      GPL/Artistic
Version:      2.55
Release:      20030714

#   package options
%option       with_fsl  yes

#   list of sources
Source0:      http://www.spamassassin.org/released/Mail-SpamAssassin-%{version}.tar.gz
Source1:      rc.spamassassin
Source2:      local.cf
Source3:      fsl.spamassassin

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030710, perl, perl-xml, perl-openpkg, make
PreReq:       OpenPKG, openpkg >= 20030710, perl, perl-xml
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl >= 1.2.0
PreReq:       fsl >= 1.2.0
%endif
AutoReq:      no
AutoReqProv:  no

%description
    SpamAssassin provides you with a way to reduce if not completely
    eliminate Unsolicited Commercial Email (SPAM) from your incoming
    email. It uses a genetic-algorithm evolved scoring system to
    identify messages which look spammy, then adds headers to the
    message so they can be filtered by the user's mail reading software.
    This distribution includes the spamd/spamc components which create a
    server that considerably speeds processing of mail.

%prep
    %setup -q -n Mail-SpamAssassin-%{version}
%if "%{with_fsl}" == "yes"
    %{l_shtool} subst \
        -e 's/openlog.*(\(.*\),\(.*\),.*)/openlog(\1,\2, LOG_USER)/' \
        spamd/spamc.c
%endif

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/spamassassin

    #   build & install spamassassin
    eval `%{l_prefix}/bin/perl -V:sitelib`
    %{l_prefix}/bin/perl-openpkg prolog
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    LDFLAGS="%{l_ldflags} %{l_fsl_ldflags}" \
    LIBS="%{l_fsl_libs}" \
    %{l_prefix}/bin/perl-openpkg install \
        INST_PREFIX="%{l_prefix}" \
        INST_SITELIB="$sitelib" \
        INST_SYSCONFDIR="%{l_prefix}/etc/spamassassin" \
        SYSCONFDIR="$RPM_BUILD_ROOT%{l_prefix}/etc/spamassassin" \
        PKG_LOCAL_RULES_DIR="$RPM_BUILD_ROOT%{l_prefix}/etc/spamassassin" \
        LOCAL_RULES_DIR="%{l_prefix}/etc/spamassassin"
    %{l_make} %{l_mflags} install
    %{l_prefix}/bin/perl-openpkg epilog

    #   install default configuration
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/spamassassin
    %{l_shtool} install -c -m 644 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        %{SOURCE local.cf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/spamassassin/

    #   create directory for PID file
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/spamassassin

    #   strip installation
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/man/man3

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        -e 's;@l_susr@;%{l_susr};g' \
        -e 's;@l_rusr@;%{l_rusr};g' \
        -e 's;@l_rgrp@;%{l_rgrp};g' \
        %{SOURCE rc.spamassassin} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install OSSP fsl configuration
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/fsl
    %{l_shtool} install -c -m 644 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        %{SOURCE fsl.spamassassin} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/etc/fsl' \
        '%config %{l_prefix}/etc/fsl/fsl.spamassassin' \
        '%config %{l_prefix}/etc/spamassassin/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

