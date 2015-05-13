##
##  mongodb.spec -- OpenPKG RPM Package Specification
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
Name:         mongodb
Summary:      Mongo Database
URL:          http://www.mongodb.org/
Vendor:       10gen, Inc.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Database
License:      AGPL
Version:      3.0.3
Release:      20150513

#   package options
%option       with_ssl  no

#   list of sources
Source0:      http://downloads.mongodb.org/src/mongodb-src-r%{version}.tar.gz
Source1:      rc.mongodb
Source2:      mongodb.conf
Patch0:       mongodb.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, gcc, gcc::with_cxx = yes, scons, python
PreReq:       OpenPKG, openpkg >= 20100101
BuildPreReq:  libpcap, libexecinfo, pcre, pcre::with_cxx = yes, snappy, v8b312
PreReq:       libpcap, libexecinfo, pcre, pcre::with_cxx = yes, snappy, v8b312
%if "%{with_ssl}" == "yes"
BuildPreReq:  openssl, x509
PreReq:       openssl, x509
%endif

%description
    MongoDB bridges the gap between key-value stores (which are fast and
    highly scalable) and traditional RDBMS systems (which provide rich
    queries and deep functionality). MongoDB (from "humongous") is a
    scalable, high-performance, open source, document-oriented database.
    Written in C++, MongoDB features: Document-oriented storage, Full
    Index Support, Replication & High Availability, Auto-Sharding,
    Querying, Fast In-Place Updates, Map/Reduce, GridFS, etc.

%track
    prog mongodb = {
        version   = %{version}
        url       = http://www.mongodb.org/downloads
        regex     = mongodb-src-r(\d+\.[02468]\.\d+)\.tar\.gz
    }

%prep
    %setup -q -n mongodb-src-r%{version}
    %patch -p0

%build
    #   patch paths
    %{l_shtool} subst %{l_value -s -a} \
        -e 's;/usr/local/include;%{l_prefix}/include;g' \
        -e 's;/usr/local/lib;%{l_prefix}/lib;g' \
        SConstruct
    %{l_shtool} subst \
        -e 's;/data/db;%{l_prefix}/var/mongo/db;g' \
        buildscripts/cleanbb.py \
        buildscripts/emr/emr.java \
        buildscripts/smoke.py \
        src/mongo/db/flushtest.cpp \
        src/mongo/db/pdfile.cpp \
        src/mongo/dbtests/perf/perftest.cpp \
        src/mongo/shell/replsettest.js \
        src/mongo/shell/servers.js \
        src/mongo/shell/servers_misc.js \
        src/mongo/shell/shardingtest.js \
        src/mongo/shell/utils.js

    #   ensure that our compiler with our flags is really used
    flags="-I`pwd`/src/third_party/boost %{l_cppflags v8b312 .}"
    flags="$flags %{l_ldflags v8b312 .}"
    mkdir tool
    ( echo "#!/bin/sh"; echo "exec %{l_cc} %{l_cflags} $flags \${1+\"\$@\"}" ) >tool/cc
    chmod a+x tool/cc; ln tool/cc tool/gcc
    ( echo "#!/bin/sh"; echo "exec %{l_cxx} %{l_cxxflags} $flags \${1+\"\$@\"}" ) >tool/c++
    chmod a+x tool/c++; ln tool/c++ tool/g++
    PATH="`pwd`/tool:$PATH"

    #   build program
    LIBDEPS_v8_SYSLIBDEP="-lv8" \
    TERM=vt100 scons \
        --prefix=%{l_prefix} \
        --distname="OpenPKG" \
        --cc="tool/gcc" \
        --cxx="tool/g++" \
        --cpppath="%{l_prefix}/include" \
        --libpath="%{l_prefix}/lib" \
        --release \
        --static \
        --allocator=system \
        --use-system-pcre \
        --use-system-snappy \
        --use-system-v8 \
        --dbg=off \
        --opt=on \
%if "%{with_ssl}" == "yes"
        --ssl \
%endif
        .

%install
    #   install program
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    for prg in \
        bsondump mongo mongobridge mongod mongodump mongoexport mongofiles \
        mongoimport mongooplog mongoperf mongorestore mongos mongosniff \
        mongostat mongotop; do
        if [ -x $prg ]; then
            %{l_shtool} install -c -s -m 755 \
                $prg $RPM_BUILD_ROOT%{l_prefix}/bin/
        fi
    done

    #   install manual pages
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -m 644 \
        debian/*.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/

    #   install default configuration
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/mongodb
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE mongodb.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/mongodb/

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.mongodb} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   create run-time directory
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var/mongodb/db \
        $RPM_BUILD_ROOT%{l_prefix}/var/mongodb/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/mongodb/run

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/mongodb/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/mongodb/*'

%files -f files

%clean

%post
    if [ $1 -eq 1 ]; then
        #   create cluster key file
        apg -n1 -a1 -m64 -x64 -M NCL \
            >$RPM_INSTALL_PREFIX/etc/mongodb/mongodb.key
        chmod 700 $RPM_INSTALL_PREFIX/etc/mongodb/mongodb.key
        chown %{l_rusr}:%{l_rgrp} $RPM_INSTALL_PREFIX/etc/mongodb/mongodb.key

        #   optionally create bundled SSL certificate/key file
%if "%{with_ssl}" == "yes"
        cat $RPM_INSTALL_PREFIX/etc/x509/example-server.crt.pem \
            $RPM_INSTALL_PREFIX/etc/x509/example-server.key.pem \
            >$RPM_INSTALL_PREFIX/etc/mongodb/mongodb.pem
        chmod 700 $RPM_INSTALL_PREFIX/etc/mongodb/mongodb.pem
        chown %{l_rusr}:%{l_rgrp} $RPM_INSTALL_PREFIX/etc/mongodb/mongodb.pem
%endif

        #   display information about next steps
        ( echo "After initially starting MongoDB with..."
          echo "    \$ $RPM_INSTALL_PREFIX/bin/openpkg rc mongodb start"
          echo "...you should immediately configure an administrator account:"
          echo "    \$ echo 'db.createUser({ user: \"admin\", pwd: \"<admin-password>\", \\ "
          echo "      roles: [ \"dbAdmin\", \"clusterAdmin\" ] });' | \\ "
          echo "      $RPM_INSTALL_PREFIX/bin/mongo --quiet admin"
          echo "Later create service account <name> for database <name>:"
          echo "    \$ echo 'use <name>; db.createUser({ user: \"<name>\", \\ "
          echo "      pwd: \"<name-password>\", roles: [ \"readWrite\", \"dbAdmin\" ] });' | \\ "
          echo "      $RPM_INSTALL_PREFIX/bin/mongo --quiet \\ "
          echo "      --username \"admin\" --password \"<admin-password>\" \\ "
          echo "      admin"
        ) | %{l_rpmtool} msg -b -t notice
    fi
    if [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} mongodb status 2>/dev/null`
        [ ".$mongodb_active" = .yes ] && %{l_rc} mongodb restart
    fi
    exit 0

%preun
    #   before erase, stop service and remove log files
    if [ $1 -eq 0 ]; then
        %{l_rc} mongodb stop 2>/dev/null
        rm -f  $RPM_INSTALL_PREFIX/var/mongodb/run/*       >/dev/null 2>&1 || true
        rm -f  $RPM_INSTALL_PREFIX/var/mongodb/log/*       >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/mongodb/db/*        >/dev/null 2>&1 || true
        rm -f  $RPM_INSTALL_PREFIX/etc/mongodb/mongodb.key >/dev/null 2>&1 || true
%if "%{with_ssl}" == "yes"
        rm -f  $RPM_INSTALL_PREFIX/etc/mongodb/mongodb.pem >/dev/null 2>&1 || true
%endif
    fi
    exit 0

