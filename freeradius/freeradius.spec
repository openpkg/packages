##
##  freeradius.spec -- OpenPKG RPM Specification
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

#   package version
%define       V_real 1.0.0-pre3
%define       V_here 1.0.0pre3

#   package information
Name:         freeradius
Summary:      FreeRADIUS Server
URL:          http://www.freeradius.org/
Vendor:       The FreeRADIUS Server Project
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        JUNK
Group:        Network
License:      GPL
Version:      %{V_here}
Release:      20040723

#   list of sources
Source0:      ftp://ftp.freeradius.org/pub/radius/freeradius-%{V_real}.tar.gz
Patch0:       freeradius.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  make, gcc, perl, openssl, openldap
PreReq:       make, gcc, perl, openssl, openldap
AutoReq:      no
AutoReqProv:  no

%description
    FreeRADIUS is one of the most modular and featureful RADIUS servers
    available today. It has been written by a team of developers who
    have more than a decade of collective experience in implementing
    and deploying RADIUS software, in software engineering, and in Unix
    package management.

%track
    prog freeradius = {
        version   = %{V_real}
        url       = ftp://ftp.freeradius.org/pub/radius/
        regex     = freeradius-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n freeradius-%{V_real}
    %patch
    %{l_shtool} subst \
        -e 's;\(LIBS *=.*  *-lldap\)";\1 -llber -lssl -lcrypto";' \
        src/modules/rlm_ldap/configure

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O} %{l_cppflags}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --localstatedir=${l_prefix}/var \
        --sysconfdir=${l_prefix}/etc \
        --disable-shared \
        --enable-static \
        --with-logdir=%{l_prefix}/var/freeradius/log \
        --with-radacctdir=%{l_prefix}/var/freeradius/radacct \
        --with-raddbdir=%{l_prefix}/etc/freeradius \
        --without-threads \
        --with-openssl-includes=%{l_prefix}/include/openssl \
        --with-openssl-libraries=%{l_prefix}/lib/ \
        --with-rlm-ldap-include-dir=%{l_prefix}/include/ \
        --with-rlm-ldap-lib-dir=%{l_prefix}/lib/ \
        --without-snmp \
        --without-rlm_eap_sim \
        --without-rlm_eap_tls \
        --without-rlm_eap_peap \
        --without-rlm_eap_ttls \
        --without-rlm_krb5 \
        --without-rlm_sql \
        --without-rlm_sql_postgresql \
        --without-rlm_dbm \
        --enable-strict-dependencies
    #   --disable-ltdl-install
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    R="$RPM_BUILD_ROOT" %{l_make} %{l_mflags} install
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

