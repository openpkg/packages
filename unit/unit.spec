##
##  unit.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2024 OpenPKG Project <http://openpkg.org/>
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
%define       V_opkg 1.25.0.1
%define       V_dist 1.25.0-1

#   package information
Name:         unit
Summary:      NGINX Unit Server
URL:          http://unit.nginx.org/
Vendor:       NGINX
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      Apache
Version:      %{V_opkg}
Release:      20210828

#   list of sources
Source0:      https://github.com/nginx/unit/archive/%{V_dist}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101

%description
    NGINX Unit is a dynamic web and application server, designed to run
    applications in multiple languages. Unit is lightweight, polyglot,
    and dynamically configured via API. The design of the server allows
    reconfiguration of specific application parameters as needed by the
    engineering or operations.

%track
    prog unit = {
        version   = %{V_dist}
        url       = https://github.com/nginx/unit/releases
        regex     = (__VER__)\.tar\.gz
    }

%prep
    %setup -q -n unit-%{V_dist}

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --cc="%{l_cc}" \
        --cc-opt="%{l_cflags -O} %{l_cppflags}" \
        --ld-opt="%{l_ldflags}" \
        --modules=%{l_prefix}/libexec/unit \
        --state=%{l_prefix}/var/unit \
        --pid=%{l_prefix}/var/unit/run/unit.pid \
        --log=%{l_prefix}/var/unit/log/unit.log \
        --control="unix:%{l_prefix}/var/unit/run/unix.sock" \
        --user=%{l_nusr} \
        --group=%{l_ngrp}
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    strip $RPM_BUILD_ROOT%{l_prefix}/sbin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

