##
##  tomcat.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
Name:         tomcat
Summary:      Apache Jakarta Tomcat
URL:          http://jakarta.apache.org/
Vendor:       Apache Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Web
License:      Apache Software License 1.1
Version:      3.3.1a
Release:      20040911

#   list of sources
Source0:      http://www.apache.org/dist/jakarta/tomcat-3/src/jakarta-tomcat-%{version}.tar.gz
Source1:      rc.tomcat
Source2:      tomcat.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130, JRE
AutoReq:      no
AutoReqProv:  no

%description
    Apache Jakarta Tomcat %{version} is a complete rewrite of Jserv and
    supplies the functionality of both a Servlet API 2.2 and a JSP 1.1
    compliant container.

%track
    prog tomcat = {
        version   = %{version}
        url       = http://www.apache.org/dist/jakarta/tomcat-3/src/
        regex     = jakarta-tomcat-(\d+\.\d+\.\w+)-src\.tar\.gz
    }

%prep
    %setup -q -n jakarta-tomcat-%{version}

%build

%install
    rm -rf $RPM_BUILD_ROOT

    #   create installation tree
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/tomcat \
        $RPM_BUILD_ROOT%{l_prefix}/share/tomcat/doc \
        $RPM_BUILD_ROOT%{l_prefix}/var/tomcat/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/tomcat/work

    #   unpack vendor distribution and relocate to final location
    %{l_tar} -cf - --exclude lib/test \
        bin/*.sh conf lib webapps |\
    ( umask 022; \
      cd $RPM_BUILD_ROOT%{l_prefix}/libexec/tomcat/; \
      %{l_tar} -xf -
    ) || exit $?

    #   patch vendor distribution
    ( cd $RPM_BUILD_ROOT%{l_prefix}/libexec/tomcat
      cat %{SOURCE tomcat.patch} |\
      sed -e 's;@l_prefix@;%{l_prefix};g' | %{l_patch} -p0
    ) || exit $?

    #   move conf to var
    mv $RPM_BUILD_ROOT%{l_prefix}/libexec/tomcat/conf \
       $RPM_BUILD_ROOT%{l_prefix}/var/tomcat/conf

    #   move webapps to var
    mv $RPM_BUILD_ROOT%{l_prefix}/libexec/tomcat/webapps \
       $RPM_BUILD_ROOT%{l_prefix}/var/tomcat/webapps

    #   provide symlinks for conf,webapps,work,logs to var
    ln -s \
        %{l_prefix}/var/tomcat/conf \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/tomcat/conf
    ln -s \
        %{l_prefix}/var/tomcat/webapps \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/tomcat/webapps
    ln -s \
        %{l_prefix}/var/tomcat/log \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/tomcat/logs
    ln -s \
        %{l_prefix}/var/tomcat/work \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/tomcat/work

    #   make scripts executable
    chmod 755 $RPM_BUILD_ROOT%{l_prefix}/libexec/tomcat/bin/*

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.tomcat} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   reach config files through etc
    mv  $RPM_BUILD_ROOT%{l_prefix}/var/tomcat/conf \
        $RPM_BUILD_ROOT%{l_prefix}/etc/tomcat
    ln -s %{l_prefix}/etc/tomcat $RPM_BUILD_ROOT%{l_prefix}/var/tomcat/conf

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %attr(755,%{l_rusr},%{l_rgrp}) %{l_prefix}/etc/tomcat/*' \
        '%attr(755,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/tomcat/log' \
        '%attr(755,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/tomcat/work' \
        '%attr(755,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/tomcat/webapps' \
        '%attr(755,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/tomcat/conf'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    #   after upgrade, restart service
    if [ $1 -eq 2 ]; then
        eval `%{l_rc} tomcat status 2>/dev/null`
        [ ".$tomcat_active" = .yes ] && %{l_rc} tomcat restart
    fi
    exit 0

%preun
    if [ $1 -eq 0 ]; then
        #   before erase, stop service and remove log files
        %{l_rc} tomcat stop 2>/dev/null
        rm -f  $RPM_INSTALL_PREFIX/var/tomcat/log/*
        rm -rf $RPM_INSTALL_PREFIX/var/tomcat/work/*
        rm -rf $RPM_INSTALL_PREFIX/var/tomcat/conf/*.id
        #   remove "deployed" webapps
        for i in $RPM_INSTALL_PREFIX/var/tomcat/webapps/*; do
            if test -d $i ; then
                rm -rf $i
            fi
        done
    fi
    exit 0

