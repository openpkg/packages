##
##  spamassassin.spec -- OpenPKG RPM Specification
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

#   FIXME: rse: build step is to be moved to the %build section when
#   FIXME: rse: perl-openpkg offers adequate support for this
#   FIXME: cs:  provide better default configuration
#   FIXME: cs:  spamc/spamd configuration not tested
#   FIXME: cs:  spamd lacks SSL support

#   package information
Name:         spamassassin
Summary:      Mail Filter Identifying Spam
URL:          http://www.spamassassin.org/
Vendor:       Justin Mason
Packager:     The OpenPKG Project
Distribution: OpenPKG [JUNK]
Group:        Mail
License:      GPL/Artistic
Version:      2.52
Release:      20030326

#   list of sources
Source0:      http://www.spamassassin.org/released/Mail-SpamAssassin-%{version}.tar.gz
Source1:      rc.spamassassin
Source2:      local.cf

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030103, perl, perl-xml, perl-openpkg, make
PreReq:       OpenPKG, openpkg >= 20030103, perl, perl-xml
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

%build

%install
    rm -rf $RPM_BUILD_ROOT

    #   build & install spamassassin
    eval `%{l_prefix}/bin/perl -V:sitelib`
    %{l_prefix}/bin/perl-openpkg prolog
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    LDFLAGS="%{l_ldflags}" \
    %{l_prefix}/bin/perl-openpkg install \
        INST_PREFIX="%{l_prefix}" \
        INST_SITELIB="$sitelib" \
        INST_SYSCONFDIR="%{l_prefix}/etc/spamassassin" \
        SYSCONFDIR="$RPM_BUILD_ROOT%{l_prefix}/etc/spamassassin" \
        PKG_LOCAL_RULES_DIR="$RPM_BUILD_ROOT%{l_prefix}/etc/spamassassin" \
        LOCAL_RULES_DIR="%{l_prefix}/etc/spamassassin"
    %{l_prefix}/bin/perl-openpkg epilog

    #   install default configuration
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/spamassassin
    %{l_shtool} install -c -m 644 \
        rules/* \
        $RPM_BUILD_ROOT%{l_prefix}/etc/spamassassin/
    %{l_shtool} install -c -m 644 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        %{SOURCE local.cf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/spamassassin/

    #   install tool manual pages
    %{l_prefix}/bin/pod2man spamassassin >spamassassin.1
    %{l_prefix}/bin/pod2man spamd/spamc.pod >spamc.1
    %{l_prefix}/bin/pod2man spamd/spamd >spamd.1
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -m 644 \
        spamassassin.1 spamc.1 spamd.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        -e 's;@l_susr@;%{l_susr};g' \
        -e 's;@l_sgrp@;%{l_sgrp};g' \
        %{SOURCE rc.spamassassin} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   create directory for PID file
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/spamassassin

    #   strip binaries
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    #   generate file list
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} \
        '%config %{l_prefix}/etc/spamassassin/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

