##
##  skey.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
Name:         skey
Summary:      S/Key One Time Password (OTP) Facility
URL:          http://www.sparc.spb.su/Skey/
Vendor:       OpenBSD
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Cryptography
License:      BSD
Version:      1.1.5
Release:      20041022

#   list of sources
Source0:      http://www.sparc.spb.su/Skey/skey-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl, make
PreReq:       OpenPKG, openpkg >= 20040130, perl
AutoReq:      no
AutoReqProv:  no

%description
    S/Key is a One Time Password (OTP) toolkit.

%track
    prog skey = {
        comment   = "tho:22.10.04: Server refuses connection"
        version   = %{version}
        url       = http://www.sparc.spb.su/Skey/
        regex     = skey-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e 's;^\(all:.*\);\1 ${SCRIPTS};' \
        -e 's;\(${INSTALL_SCRIPT} skeyprune.pl\);\1.out;' \
        Makefile.in

%build
    echo 'ac_cv_path_SENDMAIL=${ac_cv_path_SENDMAIL=false}' >config.cache
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    PERL="%{l_prefix}/bin/perl" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/skey
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/skey
    %{l_make} %{l_mflags} install \
        mansubdir=man \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        sysconfdir=$RPM_BUILD_ROOT%{l_prefix}/etc/skey
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    mv $RPM_BUILD_ROOT%{l_prefix}/man/man8/skeyprune.1 \
       $RPM_BUILD_ROOT%{l_prefix}/man/man1/skeyprune.1
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/man/man8
    rm -f $RPM_BUILD_ROOT%{l_prefix}/include/sha1.h
    rm -f $RPM_BUILD_ROOT%{l_prefix}/include/rmd160.h
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

