##
##  geoip.spec -- OpenPKG RPM Specification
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
%define       V_api_c   1.3.2
%define       V_api_pl  1.21

#   package information
Name:         geoip
Summary:      Geographic IP Resolution
URL:          http://www.maxmind.com/geoip/
Vendor:       MaxMind
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Network
License:      GPL
Version:      %{V_api_c}
Release:      20040421

#   package options
%option       with_perl   no

#   list of sources
Source0:      http://www.maxmind.com/download/geoip/api/c/GeoIP-%{V_api_c}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/Geo/Geo-IP-%{V_api_pl}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  zlib
PreReq:       zlib
AutoReq:      no
AutoReqProv:  no

%description
    Geo-IP enables you to easily lookup countries by IP addresses, even
    when Reverse DNS entries don't exist. The Geo-IP database contains
    IP Network Blocks as keys and countries as values, covering every
    public IP address.

%track
    prog geoip = {
        version   = %{version}
        url       = http://maxmind.com/download/geoip/api/c/
        regex     = GeoIP-(__VER__)\.tar\.gz
    }
    prog geoip:perl = {
        version   = %{V_api_pl}
        url       = http://www.cpan.org/modules/by-module/Geo/
        regex     = Geo-IP-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n GeoIP-%{V_api_c}
%if "%{with_perl}" == "yes"
    %setup -q -T -D -a 1 -n GeoIP-%{V_api_c}
%endif
    %{l_shtool} subst \
        -e 's;-Wall;;g' \
        -e 's;-ansi;;g' \
        Makefile.in */Makefile.in

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lz" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/geoip \
        --mandir=$RPM_BUILD_ROOT%{l_prefix}/man \
        --disable-shared
    %{l_make} %{l_mflags}
%if "%{with_perl}" == "yes"
    %{l_prefix}/bin/perl-openpkg prepare
    %{l_prefix}/bin/perl-openpkg -d Geo-IP-%{V_api_pl} --verbose \
        --args LIBS="-LlibGeoIP/.libs" \
        --args INC="-IlibGeoIP" \
        configure build
%endif

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix} \
        $RPM_BUILD_ROOT%{l_prefix}/man \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
%if "%{with_perl}" == "yes"
    %{l_prefix}/bin/perl-openpkg -d Geo-IP-%{V_api_pl} install
    find ${RPM_BUILD_ROOT}${l_prefix} -name perllocal.pod -print | xargs rm -f
    find ${RPM_BUILD_ROOT}${l_prefix} -name .packlist -print | xargs rm -f
    %{l_prefix}/bin/perl-openpkg -F perl-openpkg-files install fixate cleanup
%else
    >perl-openpkg-files
%endif
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/etc/geoip/GeoIP.conf.default
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} `cat perl-openpkg-files`

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

