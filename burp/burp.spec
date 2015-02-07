##
##  burp.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2015 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         burp
Summary:      Backup and Restore Program
URL:          http://burp.grke.net/
Vendor:       Kern Sibbald
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Filesystem
License:      AGPL
Version:      2.0.12
Release:      20150207

#   list of sources
Source0:      http://switch.dl.sourceforge.net/burp/burp-%{version}.tar.bz2
Patch0:       burp.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101
PreReq:       OpenPKG, openpkg >= 20140101
BuildPreReq:  zlib, librsync, ncurses, libiconv, uthash
PreReq:       zlib, librsync, ncurses, libiconv, uthash

%description
    Burp is a network backup and restore program. It uses librsyncync
    in order to save network traffic and to save on the amount of space
    that is used by each backup.

%track
    prog burp = {
        version   = %{version}
        url       = http://sourceforge.net/projects/burp/files/
        regex     = burp-(__VER__)
    }

%prep
    %setup -q -n burp
    %patch -p0

%build
    %{l_shtool} subst \
        -e 's;#!/bin/bash;#!%{l_bash};' \
        configs/install
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/burp \
        --sbindir=%{l_prefix}/sbin \
        --mandir=%{l_prefix}/man \
        --with-libiconv-prefix=%{l_prefix} \
        --with-openssl=%{l_prefix} \
        --disable-shared \
        --disable-nls \
        --without-x
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    %{l_gzip} -d $RPM_BUILD_ROOT%{l_prefix}/man/man8/*.gz
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/burp/*.conf'

%files -f files

%clean

