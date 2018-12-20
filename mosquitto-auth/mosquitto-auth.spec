##
##  mosquitto-auth.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2018 OpenPKG Project <http://openpkg.org/>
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
%define       V_base 0.1.3
%define       V_snap 20181220

#   package information
Name:         mosquitto-auth
Summary:      Authentication Plugin for Mosquitto MQTT Broker
URL:          https://github.com/jpmens/mosquitto-auth-plug
Vendor:       Jan-Piet Mens
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      MIT
Version:      %{V_base}.%{V_snap}
Release:      20181220

#   package options
%option       with_sqlite no
%option       with_redis  no
%option       with_ldap   no

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/mosquitto-auth-plug/mosquitto-auth-plug-%{V_snap}.tar.xz
Patch0:       mosquitto-auth.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  mosquitto
PreReq:       mosquitto
%if "%{with_sqlite}" == "yes"
BuildPreReq:  sqlite
PreReq:       sqlite
%endif
%if "%{with_redis}" == "yes"
BuildPreReq:  redis-libs
PreReq:       redis-libs
%endif
%if "%{with_ldap}" == "yes"
BuildPreReq:  openldap
PreReq:       opneldap
%endif

%description
    This is a plugin to authenticate and authorize Mosquitto MQTT broker
    users from one of several distinct back-ends: File (always), SQLite
    (optional), Redis (optional) or LDAP (optional).

%track
    prog mosquitto-auth:release = {
        version   = %{V_base}
        url       = https://github.com/jpmens/mosquitto-auth-plug/releases
        regex     = (__VER__)\.tar\.gz
    }
    prog mosquitto-auth:snapshot = {
        version   = %{V_snap}
        url       = http://download.openpkg.org/components/versioned/mosquitto-auth-plug/
        regex     = mosquitto-auth-plug-(__VER__)\.tar\.xz
    }

%prep
    %setup -q -n mosquitto-auth-plug
    %patch -p0

%build
   cp config.mk.in config.mk
   %{l_make} %{l_mflags} \
       CC="%{l_cc}" \
       CXX="%{l_cxx}" \
       CFG_CFLAGS="%{l_cflags -O} %{l_cppflags}" \
       CFG_LDFLAGS="%{l_ldflags}" \
       OPENSSLDIR=%{l_prefix} \
       MOSQUITTO_SRC=%{l_prefix} \
       BACKEND_CDB=no \
       BACKEND_MYSQL=no \
%if "%{with_sqlite}" == "yes"
       BACKEND_SQLITE=yes \
%else
       BACKEND_SQLITE=no \
%endif
       BACKEND_POSTGRES=no \
%if "%{with_redis}" == "yes"
       BACKEND_REDIS=yes \
%else
       BACKEND_REDIS=no \
%endif
%if "%{with_ldap}" == "yes"
       BACKEND_LDAP=yes \
%else
       BACKEND_LDAP=no \
%endif
       BACKEND_HTTP=no \
       BACKEND_JWT=no \
       BACKEND_MONGO=no \
       BACKEND_FILES=yes \
       BACKEND_MEMCACHED=no

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/mosquitto
    %{l_shtool} install -c -m 755 \
        np $RPM_BUILD_ROOT%{l_prefix}/sbin/mosquitto-np
    %{l_shtool} install -c -m 755 \
        auth-plug.so $RPM_BUILD_ROOT%{l_prefix}/libexec/mosquitto/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

