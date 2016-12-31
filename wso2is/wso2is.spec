##
##  wso2is.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_opkg 5.2.0
%define       V_dist 5.2.0

#   package information
Name:         wso2is
Summary:      WSO2 Identity Server
URL:          http://wso2.com/products/identity-server/
Vendor:       WSO2
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      Apache
Version:      %{V_opkg}
Release:      20161203

#   list of sources
Source0:      http://product-dist.wso2.com/products/identity-server/%{version}/wso2is-%{version}.zip
Source1:      rc.wso2is

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, infozip
PreReq:       OpenPKG, openpkg >= 20160101
PreReq:       java, JAVA-JDK
PreReq:       wso2is

%description
    WSO2 Identity Server provides sophisticated security and identity
    management of enterprise web applications, services, and APIs,
    and makes life easier for developers and architects with its
    hassle-free, minimal monitoring and maintenance requirements.

%track
    prog wso2is = {
        version   = %{V_dist}
        url       = http://wso2.com/products/identity-server/
        regex     = Version\s+(\d+\.\d+(?:\.\d+)*)
    }

%prep
    %setup -q

%build
    #   remove files causing trouble
    rm -f "repository/deployment/server/jaggeryapps/portal/themes/portal/js/shindig (copy).js"

%install
    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/wso2is \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/wso2is \
        $RPM_BUILD_ROOT%{l_prefix}/var/wso2is/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/wso2is/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/wso2is

    #   install application into application server area
    cp -rp * $RPM_BUILD_ROOT%{l_prefix}/libexec/wso2is/

    #   install rc script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.wso2is} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/libexec/wso2is' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/libexec/wso2is/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/libexec/wso2is/*/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/libexec/wso2is/*/*/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/libexec/wso2is/*/*/*/*' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/wso2is' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/wso2is/*'

%files -f files

%clean

%post
    if [ $1 -eq 1 ]; then
        #   display final hint after initial installation
        ( echo "WSO2IS is successfully installed and configured with its"
          echo "standalone server default configuration in:"
          echo "    $RPM_INSTALL_PREFIX/libexec/wso2is/"
          echo "After starting WSO2IS with"
          echo "    \$ $RPM_INSTALL_PREFIX/bin/openpkg rc wso2is start"
          echo "you may connect to its Web management interface under"
          echo "    https://127.0.0.1:9443/"
          echo "in order to further configure the WSO2IS service."
        ) | %{l_rpmtool} msg -b -t notice
    elif [ $1 -eq 2 ]; then
        #   after upgrade, restart application server
        eval `%{l_rc} wso2is status 2>/dev/null`
        [ ".$wso2is_active" = .yes ] && %{l_rc} wso2is restart
    fi
    exit 0

%preun
    #   before erase, stop service and remove log files
    if [ $1 -eq 0 ]; then
        rm -f  $RPM_INSTALL_PREFIX/var/wso2is/* >/dev/null 2>&1 || true
    fi
    exit 0

