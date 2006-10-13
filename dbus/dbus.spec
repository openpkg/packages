##
##  dbus.spec -- OpenPKG RPM Package Specification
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

#   FIXME: rse: filesystem layout has to be still adjusted for non-versioned subdirs
#   FIXME: rse: a run-command script is required for the daemon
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
Version:      0.93
Release:      20061013

#   list of sources
Source0:      http://dbus.freedesktop.org/releases/dbus-%{version}.tar.gz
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
    talk to one another. D-BUS supplies both a system daemon and a
    per-user-login-session daemon. Also, the message bus is built on top
    of a general one-to-one message passing framework, which can be used
    by any two apps to communicate directly (without going through the
    message bus daemon).

%track
    prog dbus = {
        version   = %{version}
        url       = http://dbus.freedesktop.org/releases/
        regex     = dbus-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e 's;#! /bin/bash;#!%{l_bash};' \
        tools/run-with-tmp-session-bus.sh

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O} -pthread" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags} -pthread" \
    ./configure \
        --prefix=%{l_prefix} \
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
        --with-system-pid-file=%{l_prefix}/var/dbus/run \
        --with-system-socket=%{l_prefix}/var/dbus/run/dbus.socket \
        --with-console-auth-dir=%{l_prefix}/var/dbus/run \
        --with-dbus-user=%{l_rusr}

    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

