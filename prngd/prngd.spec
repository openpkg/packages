##
##  prngd.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
Name:         prngd
Summary:      Pseudo Random Number Generator Daemon
URL:          http://www.aet.tu-cottbus.de/personen/jaenicke/postfix_tls/prngd.html
Vendor:       Lutz Jänicke
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Security
License:      PD
Version:      0.9.29
Release:      20040920

#   package options
%option       with_fsl  yes

#   list of sources
Source0:      ftp://ftp.aet.tu-cottbus.de/pub/postfix_tls/related/prngd/prngd-%{version}.tar.gz
Source1:      prngd.conf
Source2:      rc.prngd
Source3:      fsl.prngd
Patch0:       prngd.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, perl
PreReq:       OpenPKG, openpkg >= 20040130
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl >= 1.2.0
PreReq:       fsl >= 1.2.0
%endif
AutoReq:      no
AutoReqProv:  no

%description
    PRNGD is the Pseudo Random Number Generator Daemon. It offers an
    EGD compatible interface to obtain random data and is intented to
    be used as an entropy source to feed other software, especially
    software based on OpenSSL. Like EGD it calls system programs to
    collect entropy. Unlike EGD it does not generate a pool of random
    bits that can be called from other software. Rather more it feeds
    the bits gathered into the OpenSSL PRNG from which the "random
    bits" are obtained when requested. This way, PRNGD is never drained
    and can never block (unlike EGD), so it is also suitable to seed
    inetd-started programs. It also features a seed-save file, so that
    it is immediately usable after system start.

%track
    prog prngd = {
        version   = %{version}
        url       = ftp://ftp.aet.tu-cottbus.de/pub/postfix_tls/related/prngd/
        regex     = prngd-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}"
    CFLAGS="%{l_cflags -O}"
    LDFLAGS="%{l_fsl_ldflags}"
    LIBS="%{l_fsl_libs}"
    DEFS=""
    DEFS="$DEFS -DRANDSAVENAME=\\\"%{l_prefix}/var/prngd/prngd.seed\\\""
    DEFS="$DEFS -DCONFIGFILE=\\\"%{l_prefix}/etc/prngd/prngd.conf\\\""
    case "%{l_platform -t}" in
       *-freebsd*  ) ;;
       *-linux*    ) ;;
       *-sunos5.6* ) CFLAGS="$CFLAGS -DSOLARIS26"; LIBS="$SYSLIBS -lsocket -lnsl" ;;
       *-sunos*    ) CFLAGS="$CFLAGS -DSOLARIS"; LIBS="$SYSLIBS -lsocket -lnsl" ;;
    esac
    %{l_make} %{l_mflags} \
        CC="$CC" CFLAGS="$CFLAGS" DEFS="$DEFS" LIBS="$LIBS" \
        prngd prngd.man

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/prngd \
        $RPM_BUILD_ROOT%{l_prefix}/etc/prngd \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin
    %{l_shtool} install -c -s -m 755 \
        prngd $RPM_BUILD_ROOT%{l_prefix}/sbin/
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE prngd.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/prngd/
    %{l_shtool} install -c -m 644 \
        -e 's;/usr/local/bin;%{l_prefix};g' \
        prngd.man $RPM_BUILD_ROOT%{l_prefix}/man/man1/prngd.1
    touch $RPM_BUILD_ROOT%{l_prefix}/var/prngd/prngd.seed

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.prngd} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install OSSP fsl configuration
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/fsl
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE fsl.prngd} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/etc/fsl' \
        '%config %{l_prefix}/etc/fsl/fsl.prngd' \
        '%config %{l_prefix}/etc/prngd/prngd.conf'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} prngd status 2>/dev/null`
    [ ".$prngd_active" = .yes ] && %{l_rc} prngd restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} prngd stop 2>/dev/null
    rm -f $RPM_INSTALL_PREFIX/var/prngd/prngd.log* >/dev/null 2>&1 || true
    exit 0

