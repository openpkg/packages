##
##  libutempter.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         libutempter
Summary:      Privileged UTMP/WTMP Writing
URL:          ftp://ftp.altlinux.org/pub/people/ldv/utempter/
Vendor:       Erik Troan, Dmitry V. Levin
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        System
License:      LGPL
Version:      1.1.6
Release:      20120729

#   list of sources
Source0:      ftp://ftp.altlinux.org/pub/people/ldv/utempter/libutempter-%{version}.tar.bz2
Patch0:       libutempter.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101

%description
    This library provides interface for terminal emulators such as
    screen, xterm and mosh to record user sessions to utmp and wtmp
    files.

%track
    prog libutempter = {
        version   = %{version}
        url       = ftp://ftp.altlinux.org/pub/people/ldv/utempter/
        regex     = libutempter-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q
    %patch -p0

%build
    libs=""
    case "%{l_platform -t}" in
        *-freebsd* ) libs="-lutil" ;;
    esac
    %{l_make} %{l_mflags} \
        libexecdir=%{l_prefix}/libexec \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}" \
        LDFLAGS="%{l_ldflags}" \
        LIBS="$libs"

%install
    %{l_make} %{l_mflags} install \
        MKDIR="%{l_shtool} mkdir" \
        INSTALL="%{l_shtool} install" \
        libdir=%{l_prefix}/lib \
        libexecdir=%{l_prefix}/libexec \
        includedir=%{l_prefix}/include \
        man3dir=%{l_prefix}/man/man3 \
        DESTDIR=$RPM_BUILD_ROOT
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(2711,%{l_musr},%{l_sgrp}) %{l_prefix}/libexec/utempter/utempter'

%files -f files

%clean

