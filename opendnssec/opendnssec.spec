##
##  opendnssec.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2016 OpenPKG Foundation e.V. <http://openpkg.net/>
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

#   package version
%define       V_opkg 2.0.0.1
%define       V_dist 2.0.0-1

#   package information
Name:         opendnssec
Summary:      DNSSEC
URL:          http://www.opendnssec.org/
Vendor:       OpenDNSSEC AB
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      BSD/MIT
Version:      %{V_opkg}
Release:      20160716

#   list of sources
Source0:      http://dist.opendnssec.org/source/opendnssec-%{V_dist}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, perl
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  ldns, openssl, libxml, softhsm
PreReq:       ldns, openssl, libxml, softhsm

%description
    The OpenDNSSEC project announces the development of Open Source
    software that manages the security of domain names on the Internet.
    The project intends to drive adoption of Domain Name System Security
    Extensions (DNSSEC) to further enhance Internet security.

%track
    prog opendnssec = {
        version   = %{V_dist}
        url       = http://www.opendnssec.org/download/
        regex     = opendnssec-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n opendnssec-%{V_dist}

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --disable-pedantic \
        --disable-strict \
        --disable-doxygen-doc \
        --disable-doxygen-dot \
        --disable-doxygen-html \
        --with-libxml2=%{l_prefix} \
        --with-ldns=%{l_prefix} \
        --with-pkcs11-softhsm=%{l_prefix} \
        --with-ssl=%{l_prefix} \
        --with-database-backend=sqlite3 \
        --with-sqlite3=%{l_prefix} \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -f $RPM_BUILD_ROOT%{l_prefix}/etc/opendnssec/*.sample >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/var/run >/dev/null 2>&1 || true
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/opendnssec/*'

%files -f files

%clean

