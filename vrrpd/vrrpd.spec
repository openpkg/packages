##
##  vrrpd.spec -- OpenPKG RPM Specification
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

#   FIXME: rse: unfortunately currently available for FreeBSD 4 only

#   package information
Name:         vrrpd
Summary:      Virtual Router Redundancy Protocol (VRRP) Daemon
URL:          http://www.bsdshell.net/hut_vrrpimpl.html
Vendor:       The HUT Project
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        JUNK
Group:        Network
License:      BSD
Version:      0.8.7
Release:      20041022

#   package options
%option       with_fsl  yes

#   list of sources
Source0:      http://www.bsdshell.net/download/freevrrpd-%{version}.tar.gz
Source1:      vrrpd.conf
Source2:      rc.vrrpd
Source3:      fsl.vrrpd
Patch0:       vrrpd.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
%if "%{with_fsl}" == "yes"
BuildPreReq:  fsl >= 1.2.0
PreReq:       fsl >= 1.2.0
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Vrrpd is a Virtual Router Redundancy Protocol (VRRP) implementation.
    This permits you to create backups of your strategic servers with a
    redundant IP system.

%track
    prog vrrpd = {
        comment   = "tho: 21.10.04: Project moved to http://www.b0l.org , but no working download section."
        version   = %{version}
        url       = http://www.bsdshell.net/hut_fvrrpd.html
        regex     = freevrrpd-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n freevrrpd-%{version}
    %patch -p0

%build
    %{l_shtool} subst \
        -e 's;"freevrrpd";"vrrpd";' \
        vrrp_main.c
    %{l_shtool} subst \
        -e 's;/usr/local/etc/freevrrpd.conf;%{l_prefix}/etc/vrrpd/vrrpd.conf;' \
        vrrp_define.h
    %{l_shtool} subst \
        -e "s;^\\(LDADD=.*\\);\\1 %{l_fsl_ldflags} %{l_fsl_libs};" \
        Makefile
    %{l_shtool} subst \
        -e 's;<varargs\.h>;<stdarg.h>;' \
        *.[ch]
    case "%{l_platform -t}" in
        *-freebsd* ) ;;
        * ) echo "Sorry, this package currently supports FreeBSD 4 only" |\
            %{l_rpmtool} msg -t error; exit 1 ;;
    esac
    /usr/bin/make CC=/usr/bin/cc

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man8 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/etc/vrrpd \
        $RPM_BUILD_ROOT%{l_prefix}/var/vrrpd
    %{l_shtool} install -c -s -m 755 \
        freevrrpd $RPM_BUILD_ROOT%{l_prefix}/sbin/vrrpd
    %{l_shtool} install -c -m 644 \
        freevrrpd.8 $RPM_BUILD_ROOT%{l_prefix}/man/man8/vrrpd.8
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE vrrpd.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/vrrpd/
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.vrrpd} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install OSSP fsl configuration
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/fsl
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE fsl.vrrpd} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/fsl/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/etc/fsl' \
        '%config %{l_prefix}/etc/fsl/fsl.vrrpd' \
        '%config %{l_prefix}/etc/vrrpd/vrrpd.conf'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    #   after upgrade, restart service
    [ $1 -eq 2 ] || exit 0
    eval `%{l_rc} vrrpd status 2>/dev/null`
    [ ".$vrrpd_active" = .yes ] && %{l_rc} vrrpd restart
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} vrrpd stop 2>/dev/null
    rm -f $RPM_INSTALL_PREFIX/var/vrrpd/vrrpd.log* >/dev/null 2>&1 || true
    exit 0

