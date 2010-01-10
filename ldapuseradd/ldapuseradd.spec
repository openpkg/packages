##
##  ldapuseradd.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2010 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         ldapuseradd
Summary:      LDAP User Management Tools
URL:          http://www.unixdev.net/projects/ldapuseradd
Vendor:       Greg Schenzel
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        LDAP
License:      GPL
Version:      0.9
Release:      20100110

#   list of sources
Source0:      ftp://ftp.unixdev.net/pub/unixdev/ldapuseradd/%{version}/ldapuseradd-%{version}.tar.bz2
Patch0:       ldapuseradd.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  openldap
PreReq:       openldap
AutoReq:      no
AutoReqProv:  no

%description
    ldapuseradd is a set of utilities that aid in the management
    and deployment of user accounts with support for plugins to
    manage requirements. The LDAP user management toolset uses a
    highly configurable user group profile system to distinguish
    targeted services. It is like an LDAP-based useradd/mod/del drop-in
    replacement with modular features.

%track
    prog ldapuseradd = {
        version   = %{version}
        url       = http://www.unixdev.net/projects/ldapuseradd
        regex     = ldapuseradd-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        BIN_DIR=$RPM_BUILD_ROOT%{l_prefix}/bin \
        MAN_DIR=$RPM_BUILD_ROOT%{l_prefix}/man \
        LIB_DIR=$RPM_BUILD_ROOT%{l_prefix}/lib/ldapuseradd \
        CONFIG_DIR=$RPM_BUILD_ROOT%{l_prefix}/etc/ldapuseradd
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/man/cat*
    rm -f $RPM_BUILD_ROOT%{l_prefix}/etc/ldapuseradd/ldapuseradd-large.conf
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/ldapuseradd/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

