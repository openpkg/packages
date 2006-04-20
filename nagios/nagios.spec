##
##  nagios.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2006 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2006 Ralf S. Engelschall <http://engelschall.com/>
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

#   package versions
%define       V_nagios          2.2
%define       V_nagios_plugins  1.4.3

#   package information
Name:         nagios
Summary:      System and Network Monitoring
URL:          http://www.nagios.org/
Vendor:       Ethan Galstad et al.
Packager:     OpenPKG
Distribution: OpenPKG
Class:        EVAL
Group:        Network
License:      GNU
Version:      %{V_nagios}
Release:      20060420

#   package options
%option       with_perl   yes
%option       with_fsl    yes
%option       with_ldap   yes

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/sourceforge/nagios/nagios-%{V_nagios}.tar.gz
Source1:      http://osdn.dl.sourceforge.net/sourceforge/nagiosplug/nagios-plugins-%{V_nagios_plugins}.tar.gz
Source2:      etc.tar
Source3:      rc.nagios
Source4:      fsl.nagios
Patch0:       nagios.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc
PreReq:       OpenPKG, openpkg >= 20040130, apache, MTA
BuildPreReq:  zlib, jpeg, png, gd
PreReq:       zlib, jpeg, png, gd
BuildPreReq:  traceroute, openssl, openssh, coreutils, inetutils, fping, nail
PreReq:       traceroute, openssl, openssh, coreutils, inetutils, fping, nail
%if "%{with_ldap}" == "yes"
BuildPreReq:  openldap
PreReq:       openldap
%endif
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl >= 1.3.0
PreReq:       fsl >= 1.3.0
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Nagios is a system and network monitoring application. It watches
    hosts and services that you specify, alerting you when things go bad
    and when they get better.

%track
    prog nagios = {
        version   = %{V_nagios}
        url       = http://prdownloads.sourceforge.net/nagios/
        regex     = nagios-(\d+(\.\d+)+)\.tar\.gz
    }
    prog nagios:plugins = {
        version   = %{V_nagios_plugins}
        url       = http://prdownloads.sourceforge.net/nagiosplug/
        regex     = nagios-plugins-(\d+(\.\d+)+)\.tar\.gz
    }

%prep
    %setup -q
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %patch -p0
    %{l_shtool} subst \
        -e 's;LDAPLIBS=.*-lldap.*;LDAPLIBS="-lldap -llber -lssl -lcrypto";' \
        -e 's;LDAPINCLUDE=.*-I.*;LDAPINCLUDE="-I/%{l_prefix}/include";' \
        nagios-plugins-%{V_nagios_plugins}/configure

%build
    #   configure and build Nagios
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    LDFLAGS="%{l_ldflags} %{l_fsl_ldflags}" \
    LIBS="%{l_fsl_libs} -lpng -lz -ljpeg" \
    PATH_TO_TRACEROUTE="%{l_prefix}/sbin/traceroute" \
    ./configure \
        --prefix=%{l_prefix} \
        --sbindir=%{l_prefix}/cgi/nagios \
        --sysconfdir=%{l_prefix}/etc/nagios \
        --libexecdir=%{l_prefix}/libexec/nagios \
        --localstatedir=%{l_prefix}/var/nagios \
        --datadir=%{l_prefix}/share/nagios \
        --with-cgiurl=/nagios/cgi \
        --with-htmurl=/nagios \
        --with-nagios-user=%{l_rusr} \
        --with-nagios-group=%{l_rgrp} \
        --with-command-user=%{l_nusr} \
        --with-command-group=%{l_ngrp} \
        --with-gd-lib=%{l_prefix}/lib \
        --with-gd-inc=%{l_prefix}/include \
        --with-lockfile=%{l_prefix}/var/nagios/run/nagios.pid \
%if "%{with_perl}" == "yes"
        --enable-embedded-perl \
        --with-perlcache \
%endif
        --without-init-dir
    %{l_make} %{l_mflags} all
    ( cd contrib
      %{l_make} %{l_mflags} convertcfg
    ) || exit $?

    #   configure and build Nagios plugins
    ( cd nagios-plugins-%{V_nagios_plugins}/
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      LDFLAGS="%{l_ldflags} %{l_fsl_ldflags}" \
      PATH_TO_PING="%{l_prefix}/bin/gping" \
      PING_PACKETS_FIRST="yes" \
      PATH_TO_SSH="%{l_prefix}/bin/ssh" \
      LIBS="-lssl -lcrypto" \
      ./configure \
          --prefix=%{l_prefix}/libexec/nagios \
          --libexecdir=%{l_prefix}/libexec/nagios \
          --with-openssl=%{l_prefix} \
          --with-df-command=%{l_prefix}/bin/gdf \
          --with-ping-command="%{l_prefix}/bin/gping -n -c %d %s" \
          --with-nagios-user=%{l_rusr} \
          --with-nagios-group=%{l_rgrp} \
          --with-cgiurl=/nagios/cgi
      %{l_make} %{l_mflags}
    ) || exit $?

    #   generate Nagios plugin configuration
    sed -e '1,/These are some example service/d' \
        <nagios-plugins-%{V_nagios_plugins}/command.cfg \
        >plugins.txt
    ./contrib/convertcfg plugins.txt commands | \
          expand -4 | \
          sed -e 's;command[{];command {;' -e 's;^ *\};};' -e '/^$/d' | \
          sed -e 's;%{l_prefix}/libexec/nagios;$USER1$;' | \
          grep -v '^#' \
          >>etc/plugins.cfg

%install
    rm -rf $RPM_BUILD_ROOT

    #   create installation hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/nagios \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/nagios \
        $RPM_BUILD_ROOT%{l_prefix}/var/nagios/log \
        $RPM_BUILD_ROOT%{l_prefix}/var/nagios/run \
        $RPM_BUILD_ROOT%{l_prefix}/var/nagios/cmd

    #   install Nagios
    %{l_make} install DESTDIR="$RPM_BUILD_ROOT" INSTALL_OPTS="" COMMAND_OPTS=""
%if "%{with_perl}" == "yes"
    mv  $RPM_BUILD_ROOT%{l_prefix}/bin/p1.pl \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/nagios/p1.pl
%endif
    rmdir $RPM_BUILD_ROOT%{l_prefix}/var/nagios/archives

    #   install Nagios plugins
    ( cd nagios-plugins-%{V_nagios_plugins}/
      %{l_make} install DESTDIR="$RPM_BUILD_ROOT"
    ) || exit $?

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        etc/* $RPM_BUILD_ROOT%{l_prefix}/etc/nagios/

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.nagios} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install OSSP fsl configuration
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE fsl.nagios} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/etc/fsl' \
        '%config %{l_prefix}/etc/fsl/fsl.nagios' \
        '%config %{l_prefix}/etc/nagios/*' \
        '%attr(600,%{l_rusr},%{l_rgrp}) %{l_prefix}/etc/nagios/resource.cfg' \
        '%attr(-,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/nagios/*' \
        '%attr(-,%{l_nusr},%{l_ngrp}) %{l_prefix}/var/nagios/cmd'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    if [ $1 -eq 1 ]; then
        #   add hook to Apache configuration
        apacheconf="$RPM_INSTALL_PREFIX/etc/apache/apache.conf"
        if [ -f $apacheconf ]; then
            ( echo "Include $RPM_INSTALL_PREFIX/etc/nagios/apache.conf"
            ) | $RPM_INSTALL_PREFIX/lib/openpkg/rpmtool config \
                -a -i "$RPM_INSTALL_PREFIX:nagios" $apacheconf
        fi

        #   display final hints on initial installation
        ( echo "To complete this installation of Nagios please start the"
          echo "Nagios daemon (backend) Apache webserver (frontend) with:"
          echo "    \$ $RPM_INSTALL_PREFIX/etc/rc nagios start"
          echo "    \$ $RPM_INSTALL_PREFIX/etc/rc apache start"
          echo "After this you can connect to the Nagios frontend via URL"
          echo "    http://127.0.0.1/nagios/"
        ) | %{l_rpmtool} msg -b -t notice
    fi
    if [ $1 -eq 2 ]; then
        #   after upgrade, restart service
        eval `%{l_rc} nagios status 2>/dev/null`
        [ ".$nagios_active" = .yes ] && %{l_rc} nagios restart
    fi
    exit 0

%preun
    if [ $1 -eq 0 ]; then
        #   remove hook from Apache configuration
        apacheconf="$RPM_INSTALL_PREFIX/etc/apache/apache.conf"
        if [ -f $apacheconf ]; then
            $RPM_INSTALL_PREFIX/lib/openpkg/rpmtool config \
                -r -i "$RPM_INSTALL_PREFIX:nagios" $apacheconf
        fi

        #   before erase, stop service and remove log files
        %{l_rc} nagios stop 2>/dev/null
        rm -f $RPM_INSTALL_PREFIX/var/nagios/log/* >/dev/null 2>&1 || true
        rm -f $RPM_INSTALL_PREFIX/var/nagios/run/* >/dev/null 2>&1 || true
        rm -f $RPM_INSTALL_PREFIX/var/nagios/cmd/* >/dev/null 2>&1 || true
    fi
    exit 0

