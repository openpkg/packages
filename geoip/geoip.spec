##
##  geoip.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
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
%define       V_api_c   1.3.0
%define       V_api_pl  1.21

#   package information
Name:         geoip
Summary:      Geographic IP Resolution
URL:          http://www.maxmind.com/geoip/
Vendor:       MaxMind
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Network
License:      GPL
Version:      %{V_api_c}
Release:      20030929

#   package options
%option       with_perl   no

#   list of sources
Source0:      http://www.maxmind.com/download/geoip/api/c/GeoIP-%{V_api_c}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/Geo/Geo-IP-%{V_api_pl}.tar.gz
Patch0:       geoip.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20021230, gcc
PreReq:       OpenPKG, openpkg >= 20021230
BuildPreReq:  zlib
PreReq:       zlib
AutoReq:      no
AutoReqProv:  no

%description
    Geo-IP enables you to easily lookup countries by IP addresses, even
    when Reverse DNS entries don't exist. The Geo-IP database contains
    IP Network Blocks as keys and countries as values, covering every
    public IP address.

%prep
    %setup -q -n GeoIP-%{V_api_c}
    %patch -p0
%if "%{with_perl}" == "yes"
    %setup -q -D -T -a 1 -n GeoIP-%{V_api_c}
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
    ( cd Geo-IP-%{V_api_pl}
      %{l_prefix}/bin/perl Makefile.PL \
          PREFIX=$RPM_BUILD_ROOT%{l_prefix} \
          PERL=%{l_prefix}/bin/perl \
          FULLPERL=%{l_prefix}/bin/perl \
          LIBS="-L../libGeoIP/.libs" \
          INC="-I../libGeoIP"
      %{l_make} %{l_mflags}
    ) || exit $?
%endif

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix} \
        $RPM_BUILD_ROOT%{l_prefix}/man \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
%if "%{with_perl}" == "yes"
    ( cd Geo-IP-%{V_api_pl}
      %{l_make} %{l_mflags} install
    ) || exit $?
%endif
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/etc/geoip/GeoIP.conf.default
%if "%{with_perl}" != "yes"
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}
%else
    find ${RPM_BUILD_ROOT}${l_prefix} \
        -name perllocal.pod -print | xargs rm -f
    find ${RPM_BUILD_ROOT}${l_prefix} \
        -name .packlist -print | xargs rm -f
    find ${RPM_BUILD_ROOT}${l_prefix} \
        -type d -depth -print | (xargs rmdir >/dev/null 2>&1 || true) || true
    eval `%{l_prefix}/bin/perl -V:installarchlib -V:installprivlib -V:installsitearch -V:installsitelib`
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/lib/perl' \
        '%not %dir %{l_prefix}/lib/perl/*' \
        "%not %dir $installarchlib" \
        "%not %dir $installprivlib" \
        "%not %dir $installsitearch" \
        "%not %dir $installsitelib" \
        "%not %dir $installarchlib/auto" \
        "%not %dir $installprivlib/auto" \
        "%not %dir $installsitearch/auto" \
        "%not %dir $installsitelib/auto" \
        "%not %dir %{l_prefix}/lib/pkgconfig"
%endif

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

