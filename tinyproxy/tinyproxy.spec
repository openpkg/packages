##
##  tinyproxy.spec -- OpenPKG RPM Specification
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

#   package information
Name:         tinyproxy
Summary:      Tiny HTTP/HTTPS Proxy Daemon
URL:          http://tinyproxy.sourceforge.net/
Vendor:       S. Young & R.J. Kaes
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Network
License:      GPL
Version:      1.7.0
Release:      20041011

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/sourceforge/tinyproxy/tinyproxy-%{version}.tar.gz
Source1:      tinyproxy.conf
Source2:      rc.tinyproxy
Patch0:       tinyproxy.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, openssl, pcre, flex, bison, gcc
PreReq:       OpenPKG, openpkg >= 20040130, openssl, pcre
AutoReq:      no
AutoReqProv:  no

%description
    Tinyproxy is a lightweight HTTP proxy. Designed from the ground up
    to be fast and yet small, it is an ideal solution for sites where
    a full-featured HTTP proxy is required, but the system resources
    required to run a more demanding HTTP proxy are unavailable.

%track
    prog tinyproxy = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/tinyproxy/
        regex     = tinyproxy-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

    #   remove incorrectly pre-generated files
    rm -f src/grammar.c
    rm -f src/scanner.c

    #   enforce use of PCRE
    #   (mainly to work-around problems with system libraries)
    %{l_shtool} subst \
        -e 's;regex\.h;pcreposix.h;g' \
        -e 's;REGEX_H;PCREPOSIX_H;g' \
        config.h.in configure src/common.h

%build
    #   configure program
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lpcreposix -lpcre" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-config=%{l_prefix}/etc/tinyproxy/tinyproxy.conf \
        --enable-xtinyproxy

    #   build program
    %{l_make} %{l_mflags -O}

%install
    #   install program
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"

    #   post-adjust installation
    strip $RPM_BUILD_ROOT%{l_prefix}/sbin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/tinyproxy/*.dist
    rm -f $RPM_BUILD_ROOT%{l_prefix}/etc/tinyproxy/tinyproxy.conf*

    #   install default configuration
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/tinyproxy
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE tinyproxy.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/tinyproxy/

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.tinyproxy} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   create state directory
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/tinyproxy

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/tinyproxy/tinyproxy.conf' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/tinyproxy'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

