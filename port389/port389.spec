##
##  port389.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2012 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         port389
Summary:      LDAP Server
URL:          http://port389.org/
Vendor:       RedHat & Fedora Project
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        LDAP
License:      GPL
Version:      1.2.11.7
Release:      20120715

#   list of sources
Source0:      http://port389.org/sources/389-ds-base-%{version}.tar.bz2
Patch0:       port389.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20120101
PreReq:       OpenPKG, openpkg >= 20120101
BuildPreReq:  nspr, nss, svrcore, mozldap, sasl, db, icu, snmp, kerberos, pcre
PreReq:       nspr, nss, svrcore, mozldap, sasl, db, icu, snmp, kerberos, pcre

%description
    The "389 Directory Server" (formerly "Fedora Directory Server",
    formerly "Netscape Directory Server") is an Lightweight Directory
    Access Protocol (LDAP) server with multi-master capability,
    originally based on the University of Michigan "slapd" project (from
    which the popular OpenLDAP was once derived, too).

%track
    prog port389 = {
        version   = %{version}
        url       = http://port389.org/wiki/Source
        regex     = 389-ds-base-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q -n 389-ds-base-%{version}
    %patch -p0

%build
    %{l_shtool} subst \
        -e 's;include/nspr\.h;include/nspr/nspr.h;' \
        -e 's;include/nss\.h;include/nss/nss.h;' \
        -e 's;include/ldap\.h;include/mozldap/ldap/ldap.h;' \
        -e 's;-ldb-$db_libver;-ldb;' \
        configure
    CC="%{l_cc} -pthread" \
    CXX="%{l_cxx} -pthread" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-nspr-inc=%{l_prefix}/include/nspr \
        --with-nspr-lib=%{l_prefix}/lib/nspr \
        --with-nss-inc=%{l_prefix}/include/nss \
        --with-nss-lib=%{l_prefix}/lib/nss \
        --with-ldapsdk-inc=%{l_prefix}/include/mozldap/ldap \
        --with-ldapsdk-lib=%{l_prefix}/lib \
        --with-ldapsdk-bin=%{l_prefix}/bin \
        --with-sasl=%{l_prefix} \
        --with-sasl-inc=%{l_prefix}/include/sasl \
        --with-sasl-lib=%{l_prefix}/lib \
        --with-pcre=%{l_prefix} \
        --with-db=%{l_prefix} \
        --with-db-inc=%{l_prefix}/include \
        --with-db-lib=%{l_prefix}/lib \
        --with-icu=%{l_prefix} \
        --with-icu-inc=%{l_prefix}/include/icu \
        --with-icu-lib=%{l_prefix}/lib \
        --with-icu-bin=%{l_prefix}/bin \
        --with-svrcore=%{l_prefix} \
        --with-svrcore-inc=%{l_prefix}/include \
        --with-svrcore-lib=%{l_prefix}/lib \
        --with-netsnmp=%{l_prefix} \
        --with-netsnmp-inc=%{l_prefix}/include \
        --with-netsnmp-lib=%{l_prefix}/lib
    %{l_make} %{l_mflags}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

