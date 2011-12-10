##
##  node-redis.spec -- OpenPKG RPM Package Specification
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
%define       V_hiredis_tgz  20111210
%define       V_hiredis_dir  94ecd49
%define       V_redis_tgz    20111210
%define       V_redis_dir    3a7c638

#   package information
Name:         node-redis
Summary:      Node Redis Integration
URL:          https://nodejs.org/
Vendor:       Node Community
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      GPL
Version:      0
Release:      20111210

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/redis/node-hiredis-%{V_hiredis_tgz}.tar.gz
Source1:      http://download.openpkg.org/components/versioned/redis/node-redis-%{V_redis_tgz}.tar.gz
Patch0:       node-redis.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, make, gcc
PreReq:       OpenPKG, openpkg >= 20100101
BuildPreReq:  node, redis-libs
PreReq:       node, redis-libs

%description
    This package provides integration of the Redis storage backend into
    the Node server environment.

%track
    prog node-redis:hiredis = {
        version   = %{V_hiredis_tgz}
        url       = http://download.openpkg.org/components/versioned/redis/
        regex     = node-hiredis-(__VER__)\.tar\.gz
    }
    prog node-redis:redis = {
        version   = %{V_redis_tgz}
        url       = http://download.openpkg.org/components/versioned/redis/
        regex     = node-redis-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %patch -p0

%build

%install
    #   prepare hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/node_modules

    #   install "node-hiredis" package
    ( cd pietern-hiredis-node-%{V_hiredis_dir}
      CC="%{l_cc} %{l_cflags -O} %{l_cppflags redis .} %{l_ldflags redis .}" \
      CXX="%{l_cxx} %{l_cxxflags -O} %{l_cppflags redis .} %{l_ldflags redis .}" \
      npm --cache=cache --global --prefix=$RPM_BUILD_ROOT%{l_prefix} --yes install
    ) || exit $?

    #   install "node-redis" package
    ( cd mranney-node_redis-%{V_redis_dir}
      HOME=$RPM_BUILD_ROOT%{l_prefix} \
      npm --cache=cache --global --prefix=$RPM_BUILD_ROOT%{l_prefix} --yes install
    ) || exit $?

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

