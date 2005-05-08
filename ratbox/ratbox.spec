##
##  ratbox.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_server   2.1.1
%define       V_services 1.0snap20050503

#   package information
Name:         ratbox
Summary:      Internet Relay Chat (IRC) Server
URL:          http://www.ircd-ratbox.org/
Vendor:       A. Sethman, L. Hardy, E. Brocklesby et al.
Packager:     OpenPKG
Distribution: OpenPKG
Class:        EVAL
Group:        Network
License:      GPL
Version:      %{V_server}
Release:      20050508

#   list of sources
Source0:      ftp://ftp.ircd-ratbox.org/pub/ircd-ratbox/testing/ircd-ratbox-%{V_server}.tgz
Source1:      ftp://ftp.openpkg.org/sources/CPY/ratbox/ratbox-services-%{V_services}.tar.gz
Source2:      rc.ratbox
Source3:      ratbox-server.conf
Source4:      ratbox-services.conf
Patch0:       ratbox.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, bison, flex
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  openssl, zlib, sqlite
PreReq:       openssl, zlib, sqlite
AutoReq:      no
AutoReqProv:  no

%description
    IRCD-Ratbox is an advanced, stable, fast Internet Relay Chat (IRC)
    server. It is an evolution where ircd-hybrid left off. It supports
    the TS5 and TS6 protocols, and is used on EFnet and other IRC
    networks. This package also includes the Ratbox Services add-on.

%track
    prog ratbox = {
        version   = %{V_server}
        url       = ftp://ftp.ircd-ratbox.org/pub/ircd-ratbox/
        regex     = ircd-ratbox-(__VER__)\.tar\.gz
    }
    prog ratbox:services = {
        version   = %{V_services}
        url       = ftp://ftp.ircd-ratbox.org/pub/ircd-ratbox/ratbox-services/
        regex     = ratbox-services-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %patch -p0

%build
    #   build IRC server
    ( cd ircd-ratbox-%{V_server}
      %{l_shtool} subst \
          -e 's;"/ircd\.;"/server.;g' \
          -e 's;"/ircd";"/ratbox-ircd";g' \
          -e 's;ETCPATH "/server\.pid";LOGPATH "/server.pid";' \
          include/config.h include/config.h.dist
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="%{l_cppflags}" \
      LDFLAGS="%{l_ldflags}" \
      ./configure \
          --prefix=%{l_prefix} \
          --with-confdir=%{l_prefix}/etc/ratbox \
          --with-logdir=%{l_prefix}/var/ratbox \
          --with-helpdir=%{l_prefix}/share/ratbox \
          --with-moduledir=%{l_prefix}/libexec/ratbox \
          --enable-openssl=%{l_prefix} \
          --enable-zlib \
          --with-zlib-path=%{l_prefix} \
          --enable-small-net \
          --enable-shared-modules
      %{l_make} %{l_mflags -O}
    ) || exit $?

    #   build IRC services
    ( cd ratbox-services
      %{l_shtool} subst \
          -e 's;PREFIX "/services.conf";"%{l_prefix}/etc/ratbox/services.conf";' \
          -e 's;PREFIX "/services.pid";"%{l_prefix}/var/ratbox/services.pid";' \
          -e 's;LOG_DIR "/services.log";"%{l_prefix}/var/ratbox/services.log";' \
          -e 's;PREFIX "/services.db";"%{l_prefix}/var/ratbox/services.db";' \
          -e 's;PREFIX "/help/";"%{l_prefix}/share/ratbox/services/help/";' \
          include/config.h
      LIBS=""
      case "%{l_platform -t}" in
          *-sunos* ) LIBS="$LIBS -lsocket -lnsl" ;;
      esac
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="%{l_cppflags}" \
      LDFLAGS="%{l_ldflags}" \
      LIBS="$LIBS" \
      ./configure \
          --prefix=%{l_prefix} \
          --with-sqlite=%{l_prefix}
      %{l_make} %{l_mflags -O}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT

    #   install IRC server
    ( cd ircd-ratbox-%{V_server}
      %{l_shtool} subst \
          -e 's;ln -s ;ln $(DESTDIR);g' \
          help/Makefile
      %{l_shtool} mkdir -f -p -m 755 \
          $RPM_BUILD_ROOT%{l_prefix}/bin \
          $RPM_BUILD_ROOT%{l_prefix}/etc/ratbox \
          $RPM_BUILD_ROOT%{l_prefix}/libexec/ratbox \
          $RPM_BUILD_ROOT%{l_prefix}/share/ratbox \
          $RPM_BUILD_ROOT%{l_prefix}/var/ratbox
      %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
      rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/convert*
      for bin in ircd mkpasswd servlink viconf viklines vimotd; do
          mv  $RPM_BUILD_ROOT%{l_prefix}/bin/$bin \
              $RPM_BUILD_ROOT%{l_prefix}/bin/ratbox-$bin
      done
      rm -f $RPM_BUILD_ROOT%{l_prefix}/etc/ratbox/example.efnet.conf
      mv $RPM_BUILD_ROOT%{l_prefix}/etc/ratbox/ircd.motd \
         $RPM_BUILD_ROOT%{l_prefix}/etc/ratbox/server.motd
      mv $RPM_BUILD_ROOT%{l_prefix}/man/man8/ircd.8 \
         $RPM_BUILD_ROOT%{l_prefix}/man/man8/ratbox-ircd.8
    ) || exit $?

    #   install IRC services
    ( cd ratbox-services
      %{l_make} %{l_mflags} install PREFIX=$RPM_BUILD_ROOT%{l_prefix}/share/ratbox/services
      mv  $RPM_BUILD_ROOT%{l_prefix}/share/ratbox/services/ratbox-services \
          $RPM_BUILD_ROOT%{l_prefix}/bin/ratbox-services
      rmdir $RPM_BUILD_ROOT%{l_prefix}/share/ratbox/services/logs
      find $RPM_BUILD_ROOT%{l_prefix}/share/ratbox/services -type d -print | xargs chmod 755
    ) || exit $?

    #   post-adjust installation
    rmdir $RPM_BUILD_ROOT%{l_prefix}/libexec/ratbox-old
    rmdir $RPM_BUILD_ROOT%{l_prefix}/share/ratbox-old
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    chmod 755 $RPM_BUILD_ROOT%{l_prefix}/bin/*
    chmod 644 $RPM_BUILD_ROOT%{l_prefix}/etc/ratbox/*

    #   install default configuration
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/share/ratbox/etc
    mv  $RPM_BUILD_ROOT%{l_prefix}/etc/ratbox/example.conf \
        $RPM_BUILD_ROOT%{l_prefix}/share/ratbox/etc/server.conf.sample
    mv  $RPM_BUILD_ROOT%{l_prefix}/share/ratbox/services/example.conf \
        $RPM_BUILD_ROOT%{l_prefix}/share/ratbox/etc/services.conf.sample
    chmod 644 $RPM_BUILD_ROOT%{l_prefix}/share/ratbox/etc/*
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE ratbox-server.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/ratbox/server.conf
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE ratbox-services.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/ratbox/services.conf
    ( echo "Welcome to the Example IRC service"
      echo "running on server irc.example.com."
    ) >$RPM_BUILD_ROOT%{l_prefix}/etc/ratbox/server.motd

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.ratbox} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/ratbox/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/ratbox'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    #   on initial installation, create database
    if [ ! -f $RPM_INSTALL_PREFIX/var/ratbox/services.db ]; then
        $RPM_INSTALL_PREFIX/bin/sqlite \
            $RPM_INSTALL_PREFIX/var/ratbox/services.db \
            <$RPM_INSTALL_PREFIX/share/ratbox/services/schema.txt
        chown %{l_rusr}:%{l_rgrp} $RPM_INSTALL_PREFIX/var/ratbox/services.db
    fi

    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} ratbox status 2>/dev/null`
    [ ".$ratbox_active" = .yes ] && %{l_rc} ratbox restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} ratbox stop 2>/dev/null
    rm -f $RPM_INSTALL_PREFIX/var/ratbox/* >/dev/null 2>&1 || true
    exit 0

