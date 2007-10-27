##
##  pdnsd.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         pdnsd
Summary:      Proxy DNS Daemon
URL:          http://www.phys.uu.nl/~rombouts/pdnsd/
Vendor:       Thomas Moestl
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        DNS
License:      GPL
Version:      1.2.6
Release:      20071027

#   package options
%option       with_fsl  yes

#   list of sources
Source0:      http://www.phys.uu.nl/~rombouts/pdnsd/releases/pdnsd-%{version}-par.tar.gz
Source1:      rc.pdnsd
Source2:      fsl.pdnsd
Source3:      pdnsd.conf
Patch0:       pdnsd.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, make, flex, bison, gcc
PreReq:       OpenPKG, openpkg >= 20060823
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl
PreReq:       fsl
%endif
AutoReq:      no
AutoReqProv:  no

%description
    PDNSD is a proxy DNS server with permanent caching (the cache
    contents are written to hard disk on exit) that is designed to
    cope with unreachable or down DNS servers (for example in dial-in
    networking).

%track
    prog pdnsd = {
        version   = %{version}
        url       = http://www.phys.uu.nl/~rombouts/pdnsd/dl.html
        regex     = pdnsd-(__VER__)-par\.src\.rpm
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e 's;/usr/share/docs\{0,1\}/pdnsd/;%{l_prefix}/share/pdnsd/;g' \
        doc/pdnsd.{conf.5,8}.in

%build
    export CC="%{l_cc} -pthread"
    export CFLAGS="%{l_cflags -O}"
    export CPPFLAGS="%{l_cppflags}"
    export LDFLAGS="%{l_ldflags} %{l_fsl_ldflags}"
    export LIBS="%{l_fsl_libs}"
    configure_opts=""
    case "%{l_platform -t}" in
        *-freebsd* ) configure_opts="$configure_opts --disable-src-addr-disc" ;;
        *-sunos*   ) LIBS="$LIBS -lnsl -lsocket" ;;
    esac
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/pdnsd \
        --with-cachedir=%{l_prefix}/var/pdnsd \
        --with-default-id=%{l_ruid} \
        $configure_opts
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/sbin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/etc/pdnsd/pdnsd.conf.sample
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl \
        $RPM_BUILD_ROOT%{l_prefix}/share/pdnsd
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.pdnsd} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE fsl.pdnsd} $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE pdnsd.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/pdnsd/
    %{l_shtool} install -c -m 644 \
        doc/txt/*.txt $RPM_BUILD_ROOT%{l_prefix}/share/pdnsd/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/fsl/fsl.pdnsd' \
        '%config %attr(644,%{l_susr},%{l_mgrp}) %{l_prefix}/etc/pdnsd/*' \
        '%doc %{l_prefix}/share/pdnsd/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/pdnsd'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

