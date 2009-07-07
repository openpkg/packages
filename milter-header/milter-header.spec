##
##  milter-header.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2009 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         milter-header
Summary:      Mail Filter for Header Insertion
URL:          -
Vendor:       Ralf S. Engelschall
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Mail
License:      GPL
Version:      20090705
Release:      20090707

#   list of sources
Source0:      milter-header.pl
Source1:      milter-header.cfg
Source2:      rc.milter-header

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  perl, perl-util, perl-sys, perl-time
PreReq:       perl, perl-util, perl-sys, perl-time
BuildPreReq:  cfg, cfg::with_perl = yes
PreReq:       cfg, cfg::with_perl = yes
BuildPreReq:  milter, milter::with_perl = yes
PreReq:       milter, milter::with_perl = yes
AutoReq:      no
AutoReqProv:  no

%description
    milter-header is a small "milter" API based daemon that is able to
    insert arbitrary headers into mail messages.

%track
    prog milter-header = {
        disabled
        comment   = "rse: OpenPKG package is upstream source"
        version   = %{version}
        url       = http://www.openpkg.org/
        regex     = milter-header
    }

%prep
    %setup -q -c -T

%build

%install
    #   create installation hierarchy
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/milter-header \
        $RPM_BUILD_ROOT%{l_prefix}/var/milter-header

    #   install program, manual page and default configuration
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE milter-header.pl} $RPM_BUILD_ROOT%{l_prefix}/bin/milter-header
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE milter-header.cfg} $RPM_BUILD_ROOT%{l_prefix}/etc/milter-header/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.milter-header} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/milter-header/*' \
        '%attr(755,%{l_rusr},%{l_mgrp}) %{l_prefix}/var/milter-header'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} milter-header status 2>/dev/null`
    [ ".$milter_header_active" = .yes ] && %{l_rc} milter-header restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} milter-header stop 2>/dev/null
    rm -f $RPM_INSTALL_PREFIX/var/milter-header/* >/dev/null 2>&1 || true
    exit 0

