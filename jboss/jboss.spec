##
##  jboss.spec -- OpenPKG RPM Specification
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
Name:         jboss
Summary:      Open Source J2EE Application Server
URL:          http://www.jboss.org/
Vendor:       The JBoss Group
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Development
License:      GPL
Version:      3.2.7
Release:      20050129

#   package options
%option       with_compat no

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/sourceforge/jboss/jboss-%{version}-src.tar.bz2
Source1:      rc.jboss
Source2:      jboss.sh

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 2.0.0, JDK, j2se14 >= 1.4.2, ant >= 1.5
PreReq:       OpenPKG, openpkg >= 2.0.0, JDK, j2se14 >= 1.4.2, netcat
AutoReq:      no
AutoReqProv:  no

%description
    The JBoss/Server is the leading Open Source, standards-compliant,
    J2EE based application server implemented in 100% pure Java. It
    employs an J2EE conformant EJB container and comes bundled with
    Apache Tomcat as its Web container.

%track
    prog jboss = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/jboss/
        regex     = jboss-(3\.\d+\.\d+)-src.tar.bz2
    }

%prep
    %setup -q -n jboss-%{version}-src

%build
    export JAVA_HOME=`%{l_rc} --query JDK_home`
    sh build/build.sh

%install
    rm -rf $RPM_BUILD_ROOT

    #   create install directories
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/jboss \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/jboss \
        $RPM_BUILD_ROOT%{l_prefix}/var/jboss/server

    #   copy whole hierarchy to libexec
    cp -r \
        build/output/jboss-%{version}/* \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/jboss

    #   move server directory and server configuration
    cp -r \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/jboss/server/default/* \
        $RPM_BUILD_ROOT%{l_prefix}/var/jboss/server/
%if "%{with_compat}" == "no"
    mv  $RPM_BUILD_ROOT%{l_prefix}/var/jboss/server/conf/* \
        $RPM_BUILD_ROOT%{l_prefix}/etc/jboss/
    rmdir \
        $RPM_BUILD_ROOT%{l_prefix}/var/jboss/server/conf
    ln -s %{l_prefix}/etc/jboss \
        $RPM_BUILD_ROOT%{l_prefix}/var/jboss/server/conf
%endif

    #   install rc script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.jboss} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install shell environment script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE jboss.sh} $RPM_BUILD_ROOT%{l_prefix}/etc/jboss/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%dir %attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/jboss' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/jboss/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/jboss/*/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/jboss/*/*/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/jboss/*/*/*/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/jboss/*/*/*/*/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/jboss/*/*/*/*/*/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/jboss/*/*/*/*/*/*/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/jboss/*/*/*/*/*/*/*/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/jboss/*/*/*/*/*/*/*/*/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/jboss/*/*/*/*/*/*/*/*/*/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/jboss/*/*/*/*/*/*/*/*/*/*/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/jboss/*/*/*/*/*/*/*/*/*/*/*/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/jboss/*/*/*/*/*/*/*/*/*/*/*/*/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/jboss/*/*/*/*/*/*/*/*/*/*/*/*/*/*' \
%if "%{with_compat}" == "no"
        '%config %{l_prefix}/etc/jboss/*' \
        '%config %{l_prefix}/etc/jboss/*/*' \
%else
        '%config %{l_prefix}/var/jboss/server/conf/*' \
        '%config %{l_prefix}/var/jboss/server/conf/*/*' \
%endif
        '%config %{l_prefix}/var/jboss/server/deploy/*.xml'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    if [ $1 -eq 1 ]; then
        #   display final hint after initial installation
        ( echo "JBoss is successfully installed and configured with its"
          echo "'default' configuration in"
          echo "    $RPM_INSTALL_PREFIX/var/jboss/server/"
          echo "After starting JBoss with"
          echo "    \$ $RPM_INSTALL_PREFIX/etc/rc jboss start"
          echo "you may connect to its Web management interface under"
          echo "    http://127.0.0.1:8080/web-console"
          echo "in order to further configure the JBoss application server."
          echo "JBoss configuration files are located in the directory"
          echo "    $RPM_INSTALL_PREFIX/var/jboss/server/conf/"
        ) | %{l_rpmtool} msg -b -t notice
    fi

