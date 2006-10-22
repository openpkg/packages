##
##  cpu.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2006 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2006 Ralf S. Engelschall <http://engelschall.com/>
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
%define       V_real   1.4.3
%define       V_unpack 1.4.3

#   package information
Name:         cpu
Summary:      Change Password Utility for LDAP
URL:          http://cpu.sourceforge.net/
Vendor:       Blake Matheny
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        LDAP
License:      GPL
Version:      %{V_real}
Release:      20061022

#   package options
%option       with_crack   no

#   list of sources
Source0:      http://switch.dl.sourceforge.net/sourceforge/cpu/cpu-%{version}.tar.gz
Patch0:       cpu.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  openldap, openssl
PreReq:       openldap, openssl
%if "%{with_crack}" == "yes"
BuildPreReq:  cracklib
PreReq:       cracklib
%endif
AutoReq:      no
AutoReqProv:  no

%description
    CPU is an LDAP user management tool written in C and loosely based
    on FreeBSD's pw(8). The goal of CPU is to be a suitable replacement
    of the useradd/usermod/userdel utilities for administrators using an
    LDAP backend and wishing to have a suite of command line tools for
    doing the administration.

%track
    prog cpu = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/cpu/
        regex     = cpu-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n cpu-%{V_unpack}
    %patch -p0

%build
    libs=""
    case "%{l_platform -t}" in
        *-sunos* ) libs="-lsocket -lnsl" ;;
    esac
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lldap -llber -lssl -lcrypto $libs" \
    ./configure \
        --prefix=%{l_prefix} \
        --datadir=%{l_prefix}/share/cpu \
        --sysconfdir=%{l_prefix}/etc/cpu \
%if "%{with_crack}" == "yes"
        --with-libcrack=%{l_prefix} \
%endif
        --disable-shared
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man8/cpu-ldap.8
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/cpu/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

