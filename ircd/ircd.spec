##
##  ircd.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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
Name:         ircd
Summary:      IRCnet Internet Relay Chat (IRC) Server
URL:          http://www.irc.org/servers.html
Vendor:       Jarkko Oikarinen
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Network
License:      BSD
Version:      2.11.0b20
Release:      20041207

#   package options
%option       with_fsl  yes

#   list of sources
Source0:      ftp://ftp.irc.org/irc/server/BETA/irc%{version}.tgz
Source1:      rc.ircd
Source2:      ircd.conf
Source3:      fsl.ircd
Patch0:       ircd.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  zlib
PreReq:       zlib
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl >= 1.2.0
PreReq:       fsl >= 1.2.0
%endif
AutoReq:      no
AutoReqProv:  no

%description
    This is the classical IRCnet daemon. It is the server program for
    the Internet Relay Chat (IRC) service. Its function is to serve
    the client program with messages and commands. All commands and
    user messages are passed directly to the server for processing and
    relaying to other server sites.

%track
    prog ircd = {
        version   = %{version}
        url       = ftp://ftp.irc.org/irc/server/BETA/
        regex     = irc(__VER__)\.tgz
    }

%prep
    %setup -q -n irc%{version}
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O} %{l_cppflags}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags} %{l_fsl_ldflags}" \
    LIBS="%{l_fsl_libs} -lm" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/ircd \
        --libdir=%{l_prefix}/lib/ircd \
        --localstatedir=%{l_prefix}/var/ircd \
        --with-zlib-prefix=%{l_prefix} \
        --with-zlib \
        --disable-dsm
    ( cd *-*-*
      %{l_shtool} subst \
          -e 's;^#undef ZIP_LINKS;#define ZIP_LINKS;' \
          config.h
      %{l_make} %{l_mflags -O} server \
          ircd_dir=%{l_prefix} \
          ircd_conf_dir=%{l_prefix}/etc/ircd \
          ircd_var_dir=%{l_prefix}/var/ircd \
          ircd_log_dir=%{l_prefix}/var/ircd
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/var
    ( cd *-*-*
      %{l_make} %{l_mflags} install-server \
          prefix=$RPM_BUILD_ROOT%{l_prefix} \
          ircd_dir=$RPM_BUILD_ROOT%{l_prefix} \
          ircd_conf_dir=$RPM_BUILD_ROOT%{l_prefix}/etc/ircd \
          ircd_var_dir=$RPM_BUILD_ROOT%{l_prefix}/var/ircd \
          ircd_log_dir=$RPM_BUILD_ROOT%{l_prefix}/var/ircd
    ) || exit $?
    mv $RPM_BUILD_ROOT%{l_prefix}/sbin/chkconf \
       $RPM_BUILD_ROOT%{l_prefix}/sbin/ircd-chkconf
    mv $RPM_BUILD_ROOT%{l_prefix}/etc/ircd/ircd.conf.example \
       $RPM_BUILD_ROOT%{l_prefix}/etc/ircd/ircd.conf.sample
    %{l_shtool} install -c -m 644 %{SOURCE ircd.conf} \
       $RPM_BUILD_ROOT%{l_prefix}/etc/ircd/ircd.conf
    %{l_shtool} install -c -m 644 /dev/null \
        $RPM_BUILD_ROOT%{l_prefix}/etc/ircd/ircd.motd
    %{l_shtool} install -c -m 644 /dev/null \
        $RPM_BUILD_ROOT%{l_prefix}/etc/ircd/ircd.tune
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/bin
    rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man1/irc.1
    strip $RPM_BUILD_ROOT%{l_prefix}/sbin/* 2>/dev/null || true

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.ircd} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install OSSP fsl configuration
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/fsl
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE fsl.ircd} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/etc/fsl' \
        '%config %{l_prefix}/etc/fsl/fsl.ircd' \
        '%config %{l_prefix}/etc/ircd/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} ircd status 2>/dev/null`
    [ ".$ircd_active" = .yes ] && %{l_rc} ircd restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} ircd stop 2>/dev/null
    rm -f $RPM_INSTALL_PREFIX/var/ircd/ircd.log* >/dev/null 2>&1 || true
    exit 0

