##
##  sav.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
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
%define       V_sav        2.14
%define       V_ide        372

#   package information
Name:         sav
Summary:      Sophos Anti-Virus
URL:          http://www.sophos.com/products/sav/
Vendor:       Sophos Plc.
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        System
License:      Commercial/Free-Trail
Version:      %{V_sav}
Release:      20030805

#   list of sources
Source0:      http://www.sophos.com/downloads/ide/%{V_ide}_ides.zip
Source1:      http://downloads.sophos.com/dp/full/freebsd.elf.tar.Z
Source2:      http://downloads.sophos.com/dp/full/linux.intel.libc6.tar.Z
Source3:      http://downloads.sophos.com/dp/full/solaris.sparc.tar.Z
Source4:      rc.sav
Source5:      sav.conf
Source6:      sweep.sh
Source7:      wrap_open.c
%NoSource     0
%NoSource     1
%NoSource     2
%NoSource     3

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030717, gcc, infozip
PreReq:       OpenPKG, openpkg >= 20030717
AutoReq:      no
AutoReqProv:  no

%description
    This is the free-trail version of the Sophos Anti-Virus virus
    scanner for Unix.

%prep
    %integrity
    %setup -q -T -c

    #   select and decompress platform specific anti-virus engine
    case "%{l_target}" in
        *-freebsd* ) engine="%{SOURCE freebsd.elf.tar.Z}" ;;
        *-linux*   ) engine="%{SOURCE linux.intel.libc6.tar.Z}" ;;
        *-solaris* ) engine="%{SOURCE solaris.sparc.tar.Z}" ;;
        * ) echo "Sorry, platform %{l_target} not supported" 1>&2; exit 1 ;;
    esac
    %{l_gzip} -d -c $engine | %{l_tar} xf -

    #   decompress identity files (IDEs)
    ( mkdir ides; cd ides;
      %{l_prefix}/bin/unzip -x %{SOURCE %{V_ide}_ides.zip}
    ) || exit $?

    #   prepare open() wrapper (/etc/sav.conf -> %{l_prefix}/etc/sav/sav.conf)
    %{l_shtool} install -c -m 644 %{l_value -s -a} %{SOURCE wrap_open.c} ./

%build
    %{l_cc} -ldl -shared -s -o wrap_open.so wrap_open.c

%install
    rm -rf $RPM_BUILD_ROOT

    #   create directory structure
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/sav \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/lib/sav \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/sav \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/var/sav/data

    #   install open() wrapper library
    %{l_shtool} install -c -m 755 \
        wrap_open.so \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/sav/

    #   install binary wrapper script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE sweep.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/sweep

    #   install run-command script
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.sav} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install default configuration
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE sav.conf} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/sav/

    #   install SAVI library and add compatibility links
    %{l_shtool} install -c -m 755 \
        sav-install/libsavi.so.3.* \
        $RPM_BUILD_ROOT%{l_prefix}/lib/sav/
    ( cd $RPM_BUILD_ROOT%{l_prefix}/lib/sav
      %{l_shtool} mkln -s -f libsavi.so.3* libsavi.so.3
      %{l_shtool} mkln -s -f libsavi.so.3* libsavi.so.2
      %{l_shtool} mkln -s -f libsavi.so.3* libsavi.so
    ) || exit $?

    #   install original binary
    %{l_shtool} install -c -m 755 \
        sav-install/sweep \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/sav/sweep.bin

    #   install man page
    %{l_shtool} install -c -m 644 \
        sav-install/sweep.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/

    #   install virus description and identity files
    %{l_shtool} install -c -m 644 \
        sav-install/vdl-*.dat \
        $RPM_BUILD_ROOT%{l_prefix}/var/sav/data/vdl.dat
    %{l_shtool} install -c -m 644 \
        sav-install/vdl*.vdb \
        $RPM_BUILD_ROOT%{l_prefix}/var/sav/data/
    for ide in ides/*.ide; do
        %{l_shtool} install -c -m 644 \
           $ide $RPM_BUILD_ROOT%{l_prefix}/var/sav/data/
    done

    #   generate file list
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} \
        '%config %{l_prefix}/etc/sav/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

