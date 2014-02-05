##
##  nginx.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2014 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_nginx           1.5.10
%define       V_nginx_headmore  20120506
%define       V_nginx_ajp       20120506
%define       V_nginx_lua       v0.5.0rc25
%define       V_nginx_redis     v0.08rc4

#   package information
Name:         nginx
Summary:      Reverse Proxy Server
URL:          http://nginx.org/
Vendor:       Igor Sysoev
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      MIT-style
Version:      %{V_nginx}
Release:      20140205

#   package options
%option       with_ajp    no
%option       with_perl   no
%option       with_lua    no
%option       with_redis  no
%option       with_spdy   no

#   list of sources
Source0:      http://nginx.org/download/nginx-%{V_nginx}.tar.gz
Source1:      http://download.openpkg.org/components/versioned/nginx/nginx_headers_more_module-%{V_nginx_headmore}.tar.gz
Source2:      http://download.openpkg.org/components/versioned/nginx/nginx_ajp_module-%{V_nginx_ajp}.zip
Source3:      http://download.openpkg.org/components/versioned/nginx/nginx_lua_module-%{V_nginx_lua}.tar.gz
Source4:      http://download.openpkg.org/components/versioned/nginx/nginx_redis_module-%{V_nginx_redis}.tar.gz
Source5:      nginx.conf
Source6:      rc.nginx
Patch0:       nginx.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20120101
PreReq:       OpenPKG, openpkg >= 20120101
BuildPreReq:  zlib, pcre, openssl, geoip
PreReq:       zlib, pcre, openssl, geoip
%if "%{with_perl}" == "yes"
BuildPreReq:  perl
PreReq:       perl
%endif

%description
    Nginx (pronounced "engine X" is a lightweight, event-driven
    high-performance Web server/reverse proxy and e-mail (IMAP/POP3)
    proxy. It provides the following HTTP features: Handling of static
    files, index files, and auto-indexing; Reverse proxy with caching;
    Load balancing; Fault tolerance; SSL support; FastCGI support with
    caching; Name- and IP-based virtual servers; FLV streaming; MP4
    streaming; Web page access authentication; gzip compression; and
    ability to handle more than 10.000 simultaneous connections.

%track
    prog nginx:nginx = {
        version   = %{V_nginx}
        url       = http://nginx.org/en/download.html
        regex     = nginx-(__VER__)\.tar\.gz
    }
    prog nginx:nginx-headmore = {
        version   = %{V_nginx_headmore}
        url       = http://download.openpkg.org/components/versioned/nginx/
        regex     = nginx_headers_more_module-(__VER__)\.tar\.gz
    }
    prog nginx:nginx-ajp = {
        version   = %{V_nginx_ajp}
        url       = http://download.openpkg.org/components/versioned/nginx/
        regex     = nginx_ajp_module-(__VER__)\.zip
    }
    prog nginx:nginx-lua = {
        version   = %{V_nginx_lua}
        url       = http://download.openpkg.org/components/versioned/nginx/
        regex     = nginx_lua_module-(__VER__)\.tar\.gz
    }
    prog nginx:nginx-redis = {
        version   = %{V_nginx_redis}
        url       = http://download.openpkg.org/components/versioned/nginx/
        regex     = nginx_redis_module-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    %setup -q -T -D -a 1
    mv *headers-more-nginx-module* nginx_headers_more_module
%if "%{with_ajp}" == "yes"
    %setup -q -T -D -a 2
    mv *nginx_ajp_module* nginx_ajp_module
    %{l_patch} -p1 -b <nginx_ajp_module/ajp.patch
    mv nginx_ajp_module/config_1.1.4+ nginx_ajp_module/config
%endif
%if "%{with_lua}" == "yes"
    %setup -q -T -D -a 3
    mv *lua-nginx-module* nginx_lua_module
%endif
%if "%{with_redis}" == "yes"
    %setup -q -T -D -a 4
    mv *redis2-nginx-module* nginx_redis_module
%endif

%build
    #   configure program
    %{l_shtool} subst \
        -e 's;/usr/local;%{l_prefix};g' \
        auto/lib/*/conf
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags openssl .}" \
    LDFLAGS="%{l_ldflags}" \
%if "%{with_lua}" == "yes"
    LUA_INC=%{l_prefix}/include/lua \
    LUA_LIB=%{l_prefix}/lib \
%endif
    ./configure \
        --prefix=%{l_prefix} \
        --conf-path=%{l_prefix}/etc/nginx/nginx.conf \
        --error-log-path=%{l_prefix}/var/nginx/log/nginx.log \
        --pid-path=%{l_prefix}/var/nginx/var/nginx.pid \
        --lock-path=%{l_prefix}/var/nginx/var/nginx.lck \
        --http-log-path=%{l_prefix}/var/nginx/log/nginx.access.log \
        --http-client-body-temp-path=%{l_prefix}/var/nginx/tmp/cbody \
        --http-proxy-temp-path=%{l_prefix}/var/nginx/tmp/proxy \
        --http-fastcgi-temp-path=%{l_prefix}/var/nginx/tmp/fastcgi \
        --http-uwsgi-temp-path=%{l_prefix}/var/nginx/tmp/uwsgi \
        --http-scgi-temp-path=%{l_prefix}/var/nginx/tmp/scgi \
        --user=%{l_nusr} \
        --group=%{l_ngrp} \
        --add-module=`pwd`/nginx_headers_more_module \
%if "%{with_spdy}" == "yes"
        --with-http_spdy_module \
%endif
%if "%{with_ajp}" == "yes"
        --add-module=`pwd`/nginx_ajp_module \
%endif
%if "%{with_perl}" == "yes"
        --with-http_perl_module \
        --with-perl=%{l_prefix}/bin/perl \
%endif
%if "%{with_lua}" == "yes"
        --add-module=`pwd`/nginx_lua_module \
%endif
%if "%{with_redis}" == "yes"
        --add-module=`pwd`/nginx_redis_module \
%endif
        --with-http_addition_module \
        --with-http_dav_module \
        --with-http_degradation_module \
        --with-http_flv_module \
        --with-http_geoip_module \
        --with-http_gzip_static_module \
        --with-http_random_index_module \
        --with-http_realip_module \
        --with-http_secure_link_module \
        --with-http_ssl_module \
        --with-http_stub_status_module \
        --with-http_sub_module

    #   build program
    %{l_make} %{l_mflags -O}

%install
    #   install program
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT

    #   strip down installation
    strip $RPM_BUILD_ROOT%{l_prefix}/sbin/* >/dev/null 2>&1 || true

    #   install default configuration
    rm -f $RPM_BUILD_ROOT%{l_prefix}/etc/nginx/*
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/nginx
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE nginx.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/nginx/
    %{l_shtool} install -c -m 644 \
        conf/mime.types $RPM_BUILD_ROOT%{l_prefix}/etc/nginx/

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.nginx} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   create run-time directories
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/nginx/tmp/cbody \
        $RPM_BUILD_ROOT%{l_prefix}/var/nginx/tmp/proxy \
        $RPM_BUILD_ROOT%{l_prefix}/var/nginx/tmp/fastcgi \
        $RPM_BUILD_ROOT%{l_prefix}/var/nginx/tmp/uwsgi \
        $RPM_BUILD_ROOT%{l_prefix}/var/nginx/tmp/scgi \
        $RPM_BUILD_ROOT%{l_prefix}/var/nginx/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/nginx/run

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/nginx/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/nginx/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/nginx/*/*'

%files -f files

%clean

