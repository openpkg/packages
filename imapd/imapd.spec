##
##  imapd.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2002 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2002 Ralf S. Engelschall <rse@engelschall.com>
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
Name:         imapd
Summary:      Cyrus IMAP Server
URL:          http://asg.web.cmu.edu/cyrus/imapd/
Vendor:       Carnegie Mellon University
Packager:     The OpenPKG Project
Distribution: OpenPKG [REL]
Group:        Mail
License:      BSD
Version:      2.1.1
Release:      20020206

#   list of sources
Source0:      ftp://ftp.andrew.cmu.edu/pub/cyrus-mail/cyrus-imapd-%{version}.tar.gz
Patch0:       imapd.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, sasl, db3, openssl, make
PreReq:       OpenPKG, openpkg >= 20020206, sasl, db3, openssl
AutoReq:      no
AutoReqProv:  no

%description
    Cyrus IMAP Server is a IMAP and POP daemon.

%prep
    %setup -q -n cyrus-imapd-%{version}
    %patch -p0

%build
    PATH="%{l_prefix}/bin:$PATH"; export PATH
    cflags="-I%{l_prefix}/include/db3 -I%{l_prefix}/include"
    ldflags="-L%{l_prefix}/lib -ldb3"
    case "%{l_target}" in
        *-freebsd* ) ldflags="$ldflags -lpam -lcrypt" ;;
        *-solaris* ) ldflags="$ldflags -lpam"         ;;
        *-linux*   ) ldflags="$ldflags -lpam -lcrypt" ;;
    esac
    CC="%{l_cc}" \
    CPPFLAGS="$cflags" \
    CFLAGS="%{l_cflags -O} $cflags" \
    LDFLAGS="$ldflags" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-openssl=%{l_prefix} \
        --with-dbdir=%{l_prefix} \
        --with-sasl=%{l_prefix} \
        --with-statedir=%{l_prefix}/var/imapd \
        --with-auth=unix \
        --without-perl \
        --disable-sieve \
        --with-cyrus-prefix=%{l_prefix} \
        --with-cyrus-user=%{l_musr} \
        --with-cyrus-group=%{l_mgrp}
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix} \
        cyrus_prefix=$RPM_BUILD_ROOT%{l_prefix}
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/imapd
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

