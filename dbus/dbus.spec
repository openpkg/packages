##
##  dbus.spec -- OpenPKG RPM Package Specification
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

#   FIXME: rse: hard-coded -pthread might be not portable enough

#   package information
Name:         dbus
Summary:      Message Bus System
URL:          http://www.freedesktop.org/Software/dbus
Vendor:       Freedesktop Project
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        RPC
License:      AFL/GPL
Version:      1.1.0
Release:      20070526

#   list of sources
Source0:      http://dbus.freedesktop.org/releases/dbus/dbus-%{version}.tar.gz
Source1:      rc.dbus
Patch0:       dbus.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, pkgconfig, gcc
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  libxml
PreReq:       libxml
AutoReq:      no
AutoReqProv:  no

%description
    D-BUS is a message bus system, a simple way for applications to
    talk to one another. D-BUS supplies both a system daemon and a per
    user login session daemon. Also, the message bus is built on top of
    a general one to one message passing framework, which can be used
    by any two apps to communicate directly (without going through the
    message bus daemon).

%track
    prog dbus = {
        version   = %{version}
        url       = http://dbus.freedesktop.org/releases/dbus/
        regex     = dbus-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

    #   adjust filesystem layout
    %{l_shtool} subst \
        -e 's;^\(cat[^|]*|\).*;\1 sed -e "s/\\(<listen>unix:tmpdir=\\)\[^<\]\*/\\1\\/tmp/" | \\;' \
        -e 's;#! /bin/bash;#!%{l_bash};' \
        tools/run-with-tmp-session-bus.sh
    %{l_shtool} subst \
        -e 's;/dbus-1\.0;;g' \
        -e 's;dbus-1;dbus;g' \
        -e 's;\(-I\${libdir}\).*;\1/dbus/include;g' \
        dbus-1.pc.in
    %{l_shtool} subst \
        -e 's;-1\.la;.la;g' \
        test/name-test/Makefile.in dbus/Makefile.in tools/Makefile.in
    %{l_shtool} subst \
        -e 's;/dbus-1\.0;;g' \
        -e 's;/dbus-1;;g' \
        dbus/Makefile.in tools/Makefile.in bus/Makefile.in bus/session.conf.in bus/dbus-daemon.1.in
    %{l_shtool} subst \
        -e 's;\(\$(localstatedir)/run\)/dbus;\1;g' \
        bus/Makefile.in
    %{l_shtool} subst \
        -e 's;^\(dbusarchincludedir *= *\$(libdir)\)\(/include/dbus\);\1/dbus\2;g' \
        dbus/Makefile.in
    %{l_shtool} subst \
        -e 's;^\(LIBTOOL=.\)[^\ ]*;\1/bin/sh;' \
        configure

    #   platform specific fixes
    case "%{l_platform -t}" in
        *-sunos* )
            %{l_shtool} subst \
                -e 's;readdir_r;__posix_readdir_r;' \
                dbus/dbus-sysdeps-util-unix.c
            %{l_shtool} subst \
                -e 's;^\(Libs: -L\${libdir} -ldbus[^ ]*\);\1 -lsocket -lnsl;' \
                dbus-1.pc.in
            ;;
    esac

%build
    #   configure package
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O} -pthread" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags} -pthread" \
    ./configure \
        --prefix=%{l_prefix} \
        --datadir=%{l_prefix}/share/dbus \
        --sysconfdir=%{l_prefix}/etc/dbus \
        --localstatedir=%{l_prefix}/var/dbus \
        --without-x \
        --disable-qt \
        --disable-qt3 \
        --disable-glib \
        --disable-gtk \
        --disable-tests \
        --disable-ansi \
        --disable-verbose-mode \
        --disable-asserts \
        --disable-checks \
        --disable-xml-docs \
        --disable-doxygen-docs \
        --disable-gcov \
        --disable-abstract-sockets \
        --disable-gcj \
        --disable-mono \
        --disable-mono-docs \
        --disable-python \
        --disable-selinux \
        --disable-dnotify \
        --disable-shared \
        --with-xml=libxml \
        --with-session-socket-dir=%{l_prefix}/var/dbus/run \
        --with-system-pid-file=%{l_prefix}/var/dbus/run/dbus.pid \
        --with-system-socket=%{l_prefix}/var/dbus/run/dbus.socket \
        --with-console-auth-dir=%{l_prefix}/var/dbus/run \
        --with-dbus-user=%{l_rusr}

    #   build package
    %{l_make} %{l_mflags -O}

%install
    #   install package
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"

    #   strip down package
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.dbus} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/lib/pkgconfig' \
        '%config %{l_prefix}/etc/dbus/*.conf' \
        '%config %{l_prefix}/etc/dbus/system.d/*.conf'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%pre
    #   save status and stop service before upgrade
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} dbus status 2>/dev/null | tee %{l_tmpfile}`
    %{l_rc} dbus stop 2>/dev/null
    exit 0

%post
    if [ $1 -eq 2 ]; then
        #   restore status after upgrade
        eval `cat %{l_tmpfile}`; rm -f %{l_tmpfile}
        [ ".$dbus_active" = .yes ] && %{l_rc} dbus start
    fi
    exit 0

%preun
    #   stop service before erase and remove run files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} dbus stop 2>/dev/null
    rm -f $RPM_INSTALL_PREFIX/var/dbus/run/* >/dev/null 2>&1 || true
    exit 0

