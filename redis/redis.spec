##
##  redis.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2011 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_opkg 2.2.0rc4
%define       V_dist 2.2.0-rc4

#   package information
Name:         redis
Summary:      Persistent Key-Value Database
URL:          http://code.google.com/p/redis/
Vendor:       Salvatore Sanfilippo
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      BSD
Version:      %{V_opkg}
Release:      20110125

#   list of sources
Source0:      http://redis.googlecode.com/files/redis-%{V_dist}.tar.gz
Source1:      rc.redis
Source2:      redis.conf
Patch0:       redis.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, config
PreReq:       OpenPKG, openpkg >= 20100101

%description
    Redis is an advanced key-value store. It is similar to memcached
    but the dataset is not volatile, and values can be strings, exactly
    like in memcached, but also lists, sets, and ordered sets. All
    this data types can be manipulated with atomic operations to
    push/pop elements, add/remove elements, perform server side union,
    intersection, difference between sets, and so forth. Redis supports
    different kind of sorting abilities.

%track
    prog redis = {
        version   = %{V_dist}
        url       = http://code.google.com/p/redis/downloads/list
        regex     = redis-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n redis-%{V_dist}
    %patch -p0

%build
    %{l_shtool} subst \
        -e 's;/var/run/redis\.pid;%{l_prefix}/var/redis/run/redis.pid;' \
        src/redis.c
    %{l_make} %{l_mflags -O} \
        CC="%{l_cc} %{l_cflags -O}"

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/redis \
        $RPM_BUILD_ROOT%{l_prefix}/var/redis/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/redis/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/redis/db
    %{l_shtool} install -c -s -m 755 \
        src/redis-server src/redis-cli src/redis-benchmark \
        $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.redis} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE redis.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/redis/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/redis/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/redis/*'

%files -f files

%clean

