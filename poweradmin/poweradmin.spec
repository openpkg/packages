##
##  poweradmin.spec -- OpenPKG RPM Specification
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
Name:         poweradmin
Summary:      Web-based front-end for the PowerDNS
URL:          http://www.poweradmin.org/
Vendor:       The PowerAdmin Team
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Network
License:      QPL
Version:      1.2.7
Release:      20040715

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/poweradmin/poweradmin-%{version}.tar.bz2
Source1:      poweradmin.conf
Patch0:       poweradmin.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
PreReq:       apache, apache::with_mod_php = yes, apache::with_mod_php_mysql = yes
PreReq:       php, php::with_pear = yes, php::with_mysql = yes
AutoReq:      no
AutoReqProv:  no

%description
    This project is a web-based front-end for the PowerDNS
    (www.powerdns.com) DNS server. The goal is to create a web-based
    administration system that is more comprehensive in features and
    support than any other administration system currently existing. We
    aim to surpass the simplicity of webmin and keep the usability of
    phpMyAdmin.

%track
    prog poweradmin = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/poweradmin/
        regex     = poweradmin-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build

%install
    rm -rf $RPM_BUILD_ROOT

    dir=$RPM_BUILD_ROOT%{l_prefix}/libexec/poweradmin

    %{l_shtool} mkdir -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/poweradmin \
        $dir/bin \
        $dir/htdocs/inc \
        $dir/htdocs/images \
        $dir/htdocs/style \
        $RPM_BUILD_ROOT%{l_prefix}/share/poweradmin

    %{l_shtool} install -c -m 644 \
        *.php $dir/htdocs/
    %{l_shtool} install -c -m 644 \
        inc/*.php $dir/htdocs/inc/
    %{l_shtool} install -c -m 644 \
        images/* $dir/htdocs/images/
    %{l_shtool} install -c -m 644 \
        style/*.php $dir/htdocs/style/
    %{l_shtool} install -c -m 644 \
        docs/* \
        $RPM_BUILD_ROOT%{l_prefix}/share/poweradmin/
    %{l_shtool} install -c -m 644 \
        migrator.php-pa $dir/bin/migrator.php
    %{l_shtool} install -c -m 644 \
        %{SOURCE poweradmin.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/poweradmin/

    #   move install script out of htdocs
    mv $dir/htdocs/install.php $dir/bin/

    #   move config file to etc/
    mv \
        $dir/htdocs/inc/config-block.inc.php \
        $RPM_BUILD_ROOT%{l_prefix}/etc/poweradmin/config.inc.php
    ln -s \
        %{l_prefix}/etc/poweradmin/config.inc.php \
        $dir/htdocs/inc/

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} \
        '%config %{l_prefix}/etc/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

