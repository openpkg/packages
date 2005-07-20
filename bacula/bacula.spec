##
##  bacula.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2005 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <http://engelschall.com/>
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

#   package component versions
%define       V_bacula     1.37.30
%define       V_doc        20050717

#   package information
Name:         bacula
Summary:      Network backup tool
URL:          http://www.bacula.org/
Vendor:       Kern Sibbald
Packager:     OpenPKG
Distribution: OpenPKG
Class:        EVAL
Group:        System
License:      GPL
Version:      %{V_bacula}
Release:      20050720

#   package options
%option       with_server   yes
%option       with_user     %{l_musr}
%option       with_group    %{l_mgrp}
%option       with_tls      yes
%option       with_db       sqlite
%option       with_dvd      no
%option       with_mtx      no
%option       with_x11      no

#   list of sources
Source0:      http://prdownloads.sourceforge.net/bacula/bacula-%{version}.tar.gz
Source1:      ftp://ftp.openpkg.org/sources/CPY/VERSIONED/bacula-doc-%{V_doc}.tar.gz
Source2:      rc.bacula
Source3:      bconsole.sh
Patch0:       bacula.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040712, gcc, readline, odoc
PreReq:       OpenPKG, openpkg >= 20040712, readline
%if "%{with_tls}" == "yes"
PreReq:       openssl >= 0.9.8
%endif
%if "%{with_db}" == "sqlite"
PreReq:       sqlite
%endif
%if "%{with_db}" == "mysql"
PreReq:       mysql
%endif
%if "%{with_db}" == "postgres"
PreReq:       postgresql
%endif
%if "%{with_dvd}" == "yes"
PreReq:       dvdrw-tools
%endif
%if "%{with_mtx}" == "yes"
PreReq:       mtx
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Bacula is a set of computer programs that permit you (or the system
    administrator) to manage backup, recovery, and verification of computer
    data across a network of computers of different kinds. In technical
    terms, it is a network client/server based backup program. Bacula is
    relatively easy to use and efficient, while offering many advanced
    storage management features that make it easy to find and recover
    lost or damaged files.

%track
    prog bacula = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/bacula/
        regex     = bacula-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %setup -q -D -T -b 1
    %patch -p0

%build
    #   configure
    ./configure --help
    case "%{with_db}" in
           sqlite ) cfg_db="--with-sqlite=%{l_prefix}";;
            mysql ) cfg_db="--with-mysql=%{l_prefix}";;
         postgres ) cfg_db="--with-postgresql=%{l_prefix}";;
                * ) echo "with_db must be in (sqlite|mysql|postgres)" 1>&2
                    exit 1;;
    esac
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-dir-user=%{with_user}\
        --with-dir-group=%{with_group}\
        --with-sd-user=%{with_user} \
        --with-sd-group=%{with_group} \
        --with-fd-user=%{l_susr} \
        --with-fd-group=%{l_sgrp} \
        --disable-conio \
        --enable-readline \
        --with-readline=%{l_prefix} \
%if "%{with_server}" == "no"
        --enable-client-only
%endif
%if "%{with_tls}" == "yes"
        --with-openssl=%{l_prefix} \
%endif
        $cfg_db \
%if "%{with_x11}" == "yes"
        --with-x \
%endif
        --sysconfdir=%{l_prefix}/etc/bacula \
        --mandir=%{l_prefix}/man \
        --with-scriptdir=%{l_prefix}/libexec/bacula \
        --with-working-dir=%{l_prefix}/var/bacula \
        --with-pid-dir=%{l_prefix}/var/bacula/run \
        --with-subsys-dir=%{l_prefix}/var/bacula/run/subsys
    #   build
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT

    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/bacula \
        $RPM_BUILD_ROOT%{l_prefix}/etc/bacula \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/var/bacula \
        $RPM_BUILD_ROOT%{l_prefix}/var/bacula/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/bacula/run/subsys \
        $RPM_BUILD_ROOT%{l_prefix}/man/man8 \
        $RPM_BUILD_ROOT%{l_prefix}/share/bacula/docs \
        $RPM_BUILD_ROOT%{l_prefix}/share/bacula/examples \
        $RPM_BUILD_ROOT%{l_prefix}/share/bacula/examples/default-config \
        $RPM_BUILD_ROOT%{l_docdir}/bacula

    %{l_make} %{l_mflags} DESTDIR=$RPM_BUILD_ROOT install
    strip $RPM_BUILD_ROOT%{l_prefix}/sbin/* 2>/dev/null || true
    ( cd $RPM_BUILD_ROOT%{l_prefix}/libexec/bacula &&
      for unwanted in bconsole startmysql stopmysql; do
          rm -f $unwanted;
      done
    ) || exit $?
    rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man8/bacula.8.gz

    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE bconsole.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/bconsole
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        -e 's,@busr@,%{with_user},g' \
        -e 's,@bgrp@,%{with_group},g' \
        -e 's,@with_server@,%{with_server},g' \
        %{SOURCE rc.bacula} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   documentation/examples
    %{l_shtool} install -c -m 644 \
        -e 's,/usr/share/doc/bacula-<version>,%{l_prefix}/doc/bacula,' \
        scripts/bacula.man $RPM_BUILD_ROOT%{l_prefix}/man/man8/bacula.8
    if   %{l_odoc} -F
    then echo "WARNING: will not package auxiliary documentation" 1>&2
    else mv ../bacula-doc-%{V_doc}/* $RPM_BUILD_ROOT%{l_docdir}/bacula
          #   % {l_odoc} -ame % {SOURCE % {name}.spec}
          #   sometimes i'm so ... _tired_
          %{l_odoc} -ame `dirname %{SOURCE bconsole.sh}`/bacula.spec
    fi

    #   create file list
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(750,%{with_user},%{with_group}) %{l_prefix}/var/bacula' \
        '%attr(750,%{with_user},%{with_group}) %{l_prefix}/var/bacula/run' \
        '%attr(750,%{with_user},%{with_group}) %{l_prefix}/var/bacula/run/subsys' \
        '%config %{l_prefix}/etc/bacula/bconsole.conf' \
        '%config %{l_prefix}/etc/bacula/bacula-sd.conf' \
        '%config %{l_prefix}/etc/bacula/bacula-fd.conf' \
        '%config %{l_prefix}/etc/bacula/bacula-dir.conf'

%files -f files
    %docdir %{l_docdir}

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    %{l_rc} -v bacula restart

%preun
    #   before erase, stop service and remove working files
    %{l_rc} -v bacula stop
    rm -rf $RPM_INSTALL_PREFIX/var/bacula
    exit 0

