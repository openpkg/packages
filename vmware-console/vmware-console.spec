##
##  vmware-console.spec -- OpenPKG RPM Specification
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

#   package version
%define       V_version 2.5.1
%define       V_built   6192

#   package information
Name:         vmware-console
Summary:      VMWare GSX/ESX Remote Console
URL:          http://www.vmware.com/
Vendor:       VMWare, Inc.
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        System
License:      Commercial
Version:      %{V_version}.%{V_built}
Release:      20040207

#   list of sources
Source0:      http://www.vmware.com/::/VMware-console-%{V_version}-%{V_built}.tar.gz
Source1:      vmware-console.sh
Source2:      vmware-console.mk
Source3:      vmware-console.c
Source4:      vmware-console.so
%NoSource     0

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl
PreReq:       OpenPKG, openpkg >= 20040130, X11
AutoReq:      no
AutoReqProv:  no

%description
    This is the Linux/X11 based remote console for VMWare GSX/ESX Server
    virtual machines. It can be used under Linux/ix86 and FreeBSD/ix86.

%track
    prog vmware-console = {
        disabled
        version   = %{V_version}-%{V_built}
        url       = http://www.vmware.com/
        regex     = vmware-console-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n vmware-console-distrib
    #   rpmlint workarounds: %{SOURCE vmware-console.mk} %{SOURCE vmware-console.c}

%build
    #   check for suppirted platforms
    case "%{l_platform -t}" in
        i?86-freebsd* ) target="freebsd" ;;
        i?86-linux*   ) target="linux"   ;;
        * ) echo "Platform \"%{l_platform -t}\" not supported"; exit 1 ;;
    esac

%install
    #   execute VMWare standard installer
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} subst -v \
        -e 's;$> == 0;1;' \
        -e "s;/etc/services;$RPM_BUILD_ROOT%{l_prefix}/etc/vmware-console/services;g" \
        -e "s;/etc/vmware-api;$RPM_BUILD_ROOT%{l_prefix}/etc/vmware-console;g" \
        -e "s;/etc/vmware-console;$RPM_BUILD_ROOT%{l_prefix}/etc/vmware-console;g" \
        -e "s;/etc/vmware\\([^-]\\);$RPM_BUILD_ROOT%{l_prefix}/etc/vmware-console\\1;g" \
        bin/vmware-uninstall-console.pl
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/vmware-console
    export PAGER=cat
    ( echo ""; echo "yes"
      echo "$RPM_BUILD_ROOT%{l_prefix}/bin"; echo "yes"
      echo ""; echo "yes"
      echo ""; echo "yes"
      echo ""; echo "yes"
      echo ""
    ) | %{l_prefix}/bin/perl vmware-install.pl

    #   post-adjust installation files
    %{l_gzip} -d $RPM_BUILD_ROOT%{l_prefix}/man/man1/vmware-console.1.gz
    %{l_shtool} subst \
        -e "s;$RPM_BUILD_ROOT%{l_prefix};%{l_prefix};g" \
        $RPM_BUILD_ROOT%{l_prefix}/etc/vmware-console/config \
        $RPM_BUILD_ROOT%{l_prefix}/etc/vmware-console/locations

    #   strip down installation
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/doc
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/vmware-console/perl
    rm -f $RPM_BUILD_ROOT%{l_prefix}/etc/vmware-console/installer.sh
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/vmware-uninstall-console.pl

    #   install open(2) wrapper
    mv  $RPM_BUILD_ROOT%{l_prefix}/bin/vmware-console \
        $RPM_BUILD_ROOT%{l_prefix}/lib/vmware-console/bin/vmware-console
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE vmware-console.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/vmware-console
    %{l_shtool} install -c -m 755 \
        %{SOURCE vmware-console.so} \
        $RPM_BUILD_ROOT%{l_prefix}/lib/vmware-console/bin/vmware-console.so

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

