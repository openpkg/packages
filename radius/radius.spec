##
##  radius.spec -- OpenPKG RPM Specification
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

#   package information
Name:         radius
Summary:      GNU RADIUS Server
URL:          http://www.gnu.org/software/radius/
Vendor:       Free Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG [PLUS]
Group:        Network
License:      GPL
Version:      0.96.4
Release:      20030613

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/radius/gnu-radius-%{version}.tar.gz
Source1:      rc.radius
Patch0:       radius.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, make, flex, bison, m4, gcc
PreReq:       OpenPKG, openpkg >= 20020206
AutoReq:      no
AutoReqProv:  no

%description
    Radius is a server for remote user authentication and accounting.
    Its primary use is for Internet Service Providers, though it may as
    well be used on any network that needs a centralized authentication
    and/or accounting service for its workstations. The package includes
    an authentication and accounting server and administrator tools.

%prep
    %setup -q -n gnu-radius-%{version}
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/radius \
        --localstatedir=%{l_prefix}/var/radius \
        --enable-add-includes="-I%{l_prefix}/include" \
        --enable-add-libs="-L%{l_prefix}/lib" \
        --disable-maintainer-mode \
        --without-guile \
        --without-server-guile \
        --enable-snmp \
        --disable-pam \
        --disable-nls
    %{l_shtool} subst \
        -e "s;/var/log;%{l_prefix}/var/radius/log;g" \
        -e "s;/var/run;%{l_prefix}/var/radius/run;g" \
        config.status config.cache
    ./config.status
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/var/radius/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/radius/run
    %{l_shtool} subst \
        -e "s;%{l_prefix}/etc;$RPM_BUILD_ROOT%{l_prefix}/etc;g" \
        -e "s;%{l_prefix}/var;$RPM_BUILD_ROOT%{l_prefix}/var;g" \
        `find . -name Makefile -print`
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        %{SOURCE rc.radius} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    rm -f $RPM_BUILD_ROOT%{l_prefix}/etc/radius/raddb/.cvsignore
    rm -f $RPM_BUILD_ROOT%{l_prefix}/etc/radius/raddb/\#users\#
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

