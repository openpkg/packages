##
##  ntp.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2014 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_major 4
%define       V_minor 2
%define       V_micro 8

#   package information
Name:         ntp
Summary:      Network Time Protocol (NTP) Daemon
URL:          http://www.ntp.org/
Vendor:       David L. Mills
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        CORE
Group:        Network
License:      BSD-style
Version:      %{V_major}.%{V_minor}.%{V_micro}
Release:      20141222

#   package options
%option       with_fsl     yes
%option       with_crypto  yes
%option       with_sntp    yes
%option       with_local   yes

#   list of sources
Source0:      http://www.eecis.udel.edu/~ntp/ntp_spool/ntp%{V_major}/ntp-%{V_major}.%{V_minor}/ntp-%{version}.tar.gz
Source1:      ntp-doc.tar.gz
Source2:      ntp.conf
Source3:      rc.ntp
Source4:      fsl.ntp
Patch0:       ntp.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, make
PreReq:       OpenPKG, openpkg >= 20100101
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl
PreReq:       fsl
%endif
%if "%{with_crypto}" == "yes"
BuildPreReq:  openssl, gcc
PreReq:       openssl
%endif

%description
    The Network Time Protocol (NTP) is used to synchronize the time
    of a computer client or server to another server or reference
    time source, such as a radio or satellite receiver or modem. It
    provides accuracies typically within a millisecond on LANs and
    up to a few tens of milliseconds on WANs relative to Coordinated
    Universal Time (UTC) via a Global Positioning Service (GPS)
    receiver, for example. Typical NTP configurations utilize multiple
    redundant servers and diverse network paths in order to achieve high
    accuracy and reliability. Some configurations include cryptographic
    authentication to prevent accidental or malicious protocol attacks
    and some provide automatic server discovery using IP multicast.

%track
    prog ntp = {
        version   = %{version}
        url       = http://www.ntp.org/downloads.html
        regex     = ntp-(\d+\.\d+\.\d+(p\d+)?)\.tar\.gz
    }

%prep
    %setup -q -n ntp-%{version}
    %setup -q -n ntp-%{version} -T -D -a 1
    %patch -p0

%build
    #   configure program
    ( case "%{l_platform -t}" in
          *-netbsd* ) echo "ac_cv_header_sys_soundcard_h=no" >>config.cache ;;
      esac
    ) >config.cache
    %{l_shtool} subst \
        -e 's;\(CFLAGS="$CFLAGS -W.*\);#\1;g' \
        configure
    AUTOCONF=true \
    AUTOMAKE=true \
    ACLOCAL=true \
    AUTOHEADER=true \
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    LDFLAGS="%{l_fsl_ldflags}" \
%if "%{with_crypto}" == "yes"
    LIBS="%{l_fsl_libs} -lcrypto" \
%else
    LIBS="%{l_fsl_libs}" \
%endif
    ./configure \
        --cache-file=./config.cache \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
%if "%{with_sntp}" == "yes"
        --with-sntp \
%endif
%if "%{with_local}" == "yes"
        --enable-LOCAL-CLOCK \
%endif
%if "%{with_crypto}" == "yes"
        --with-crypto \
        --with-openssl-libdir=%{l_prefix}/lib \
        --with-openssl-incdir=%{l_prefix}/include \
%else
        --without-crypto \
        --without-openssl-libdir \
        --without-openssl-incdir \
%endif
        --enable-ntpdate-step \
        --without-lineeditlibs \
        --without-net-snmp-config \
        --without-ntpsnmpd
    %{l_shtool} subst \
        -e 's;\(CONFIG_FILE[^"]*"\)/etc/ntp.conf;\1%{l_prefix}/etc/ntp/ntp.conf;' \
        include/ntp_config.h ntpdate/ntptime_config.c

    #   build program
    %{l_make} %{l_mflags -O}

%install
    #   install program
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"

    #   install manual pages
    ( cd ntp-doc
      %{l_shtool} mkdir -f -p -m 755 \
          $RPM_BUILD_ROOT%{l_prefix}/man/man5
      %{l_shtool} install -c -m 644 \
          *.5 $RPM_BUILD_ROOT%{l_prefix}/man/man5/
      %{l_shtool} mkdir -f -p -m 755 \
          $RPM_BUILD_ROOT%{l_prefix}/man/man8
      %{l_shtool} install -c -m 644 *.8 \
          $RPM_BUILD_ROOT%{l_prefix}/man/man8/
    ) || exit $?

    #   install default configuration
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/ntp
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE ntp.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/ntp/

    #   post-adjust installation
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/ntp/ntpd.stat
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/ntp

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.ntp} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install OSSP fsl configuration
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/fsl
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE fsl.ntp} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/fsl/fsl.ntp' \
        '%config %{l_prefix}/etc/ntp/ntp.conf'

%files -f files

%clean

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} ntp status 2>/dev/null`
    [ ".$ntp_active" = .yes ] && %{l_rc} ntp restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} ntp stop 2>/dev/null
    rm -f $RPM_INSTALL_PREFIX/var/ntp/ntp.log* >/dev/null 2>&1 || true
    exit 0

