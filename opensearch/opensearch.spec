##
##  opensearch.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2022 OpenPKG Project <http://openpkg.org/>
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
%define       V_opkg        2.1.0
%define       V_dist        2.1.0

#   package information
Name:         opensearch
Summary:      Enterprise Indexing and Search Server
URL:          http://opensearch.org/
Vendor:       Elastic & AWS
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        PLUS
Group:        Database
License:      Apache
Version:      %{V_opkg}
Release:      20220708

#   list of sources
Source0:      https://artifacts.opensearch.org/releases/bundle/opensearch/%{version}/opensearch-%{version}-linux-x64.tar.gz
Source1:      rc.opensearch
Source2:      opensearch.yml
Patch0:       opensearch.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, infozip
PreReq:       OpenPKG, openpkg >= 20160101, java, JAVA-JDK, apg, curl, jna

%description
    OpenSearch (a fork of ElasticSearch) is a powerful distributed
    RESTful Indexing and Search Server, built in top of the Apache
    Lucense search engine.

%track
    prog opensearch = {
        version   = %{V_dist}
        url       = https://opensearch.org/downloads.html
        regex     = opensearch-(\d+\.\d+\.\d+)-linux-x64\.tar\.gz
    }

%prep
    %setup -q -n opensearch-%{V_dist}
    %patch -p0

%build
    #   patch files
    %{l_shtool} subst \
        -e 's;/bin/bash;%{l_bash};g' \
        bin/opensearch \
        bin/opensearch-certgen \
        bin/opensearch-certutil \
        bin/opensearch-cli \
        bin/opensearch-croneval \
        bin/opensearch-env \
        bin/opensearch-keystore \
        bin/opensearch-migrate \
        bin/opensearch-plugin \
        bin/opensearch-saml-metadata \
        bin/opensearch-setup-passwords \
        bin/opensearch-sql-cli \
        bin/opensearch-syskeygen \
        bin/opensearch-translog \
        bin/opensearch-users \
        bin/x-pack-env \
        bin/x-pack-security-env \
        bin/x-pack-watcher-env \
        bin/x-pack/certgen \
        bin/x-pack/certutil \
        bin/x-pack/croneval \
        bin/x-pack/migrate \
        bin/x-pack/saml-metadata \
        bin/x-pack/setup-passwords \
        bin/x-pack/sql-cli \
        bin/x-pack/syskeygen \
        bin/x-pack/users

    #   strip down distribution
    rm -f [A-Z]*
    find . -name "*.orig" -print | xargs rm -f

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/opensearch \
        $RPM_BUILD_ROOT%{l_prefix}/lib/opensearch \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/opensearch/plugins \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/opensearch/scripts \
        $RPM_BUILD_ROOT%{l_prefix}/var/opensearch/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/opensearch/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/opensearch/tmp \
        $RPM_BUILD_ROOT%{l_prefix}/var/opensearch/db

    #   install program components
    rm -f bin/*.bat bin/*.exe
    cp -r * \
        $RPM_BUILD_ROOT%{l_prefix}/lib/opensearch/

    #   replace JNA library
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/opensearch/lib/jna-*.jar
    ln -s ../../jna.jar \
        $RPM_BUILD_ROOT%{l_prefix}/lib/opensearch/lib/jna.jar

    #   install link to configuration files
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/opensearch/config >/dev/null 2>&1 || true
    ln -s ../../etc/opensearch \
        $RPM_BUILD_ROOT%{l_prefix}/lib/opensearch/config

    #   install link to plugins directory
    rmdir $RPM_BUILD_ROOT%{l_prefix}/lib/opensearch/plugins >/dev/null 2>&1 || true
    ln -s ../../libexec/opensearch/plugins \
        $RPM_BUILD_ROOT%{l_prefix}/lib/opensearch/plugins

    #   install link to scripts directory
    rmdir $RPM_BUILD_ROOT%{l_prefix}/lib/opensearch/scripts >/dev/null 2>&1 || true
    ln -s ../../libexec/opensearch/scripts \
        $RPM_BUILD_ROOT%{l_prefix}/lib/opensearch/scripts

    #   install link to log directory
    rmdir $RPM_BUILD_ROOT%{l_prefix}/lib/opensearch/logs >/dev/null 2>&1 || true
    ln -s ../../var/opensearch/log \
        $RPM_BUILD_ROOT%{l_prefix}/lib/opensearch/logs

    #   install wrapper commands
    for prog in opensearch opensearch-plugin opensearch-keystore opensearch-translog; do
        (   echo "#!/bin/sh"
            echo "eval \`JAVA_PLATFORM=\"sun-jdk\" %{l_prefix}/bin/java-toolkit -e\`"
            echo "export ES_HOME=\"%{l_prefix}/lib/opensearch\""
            echo "export ES_PATH_CONF=\"%{l_prefix}/etc/opensearch\""
            echo "export ES_TMPDIR=\"%{l_prefix}/var/opensearch/tmp\""
            echo "exec %{l_prefix}/lib/opensearch/bin/$prog \${1+\"\$@\"}"
        ) >$prog
        %{l_shtool} install -c -m 755 \
            $prog $RPM_BUILD_ROOT%{l_prefix}/bin/$prog
    done

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE opensearch.yml} $RPM_BUILD_ROOT%{l_prefix}/etc/opensearch/
    %{l_shtool} install -c -m 644 \
        config/jvm.options config/log4j2.properties \
        $RPM_BUILD_ROOT%{l_prefix}/etc/opensearch/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.opensearch} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/opensearch/*' \
        '%dir %attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/etc/opensearch' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/opensearch' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/opensearch/*'

%files -f files

%clean

%post
    if [ $1 -eq 1 ]; then
        #   Create initial ElasticSearch keystore
        echo "Create initial ElasticSearch keystore" | \
            %{l_rpmtool} msg -b -t notice
        su - %{l_rusr} -c \
            "LC_CTYPE=C; export LC_CTYPE; umask 077; \
            $RPM_INSTALL_PREFIX/bin/opensearch-keystore create"

        #   display final hints on initial installation
        (   echo "By default, ElasticSearch runs its server process on IPv4 address"
            echo "127.0.0.1, TCP port 9200. Start the ElasticSearch server by running:"
            echo "    \$ $RPM_INSTALL_PREFIX/bin/openpkg rc opensearch start"
            echo "Connect to ElasticSearch via REST through the URL:"
            echo "    http://localhost:9200/"
        ) | %{l_rpmtool} msg -b -t notice
    fi
    if [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} opensearch status 2>/dev/null`
        [ ".$opensearch_active" = .yes ] && %{l_rc} opensearch restart
    fi
    exit 0

%preun
    if [ $1 -eq 0 ]; then
        #   before erase, stop service and remove runtime files
        %{l_rc} opensearch stop 2>/dev/null
        rm -f  $RPM_INSTALL_PREFIX/etc/opensearch/*.keystore >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/opensearch/run/*      >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/opensearch/log/*      >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/opensearch/tmp/*      >/dev/null 2>&1 || true
        rm -rf $RPM_INSTALL_PREFIX/var/opensearch/db/*       >/dev/null 2>&1 || true
    fi
    exit 0

