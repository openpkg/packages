##
##  sge.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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

#   FIXME: rse: TODO: rc.sge incomplete
#   FIXME: rse: TODO: % post incomplete

#   package version
%define       V_opkg 6.1.2
%define       V_dist 61u2
%define       V_area 7/149

#   package information
Name:         sge
Summary:      Sun Grid Engine
URL:          http://gridengine.sunsource.net/
Vendor:       Sun Microsystems, Inc.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        JUNK
Group:        System
License:      SISSL
Version:      %{V_opkg}
Release:      20070905

#   list of sources
Source0:      http://www.sunsource.net/files/documents/%{V_area}/sge-V%{V_dist}_TAG-src.tar.gz
Source1:      rc.sge
Patch0:       sge.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, tcsh, gcc
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  db, openssl
PreReq:       db, openssl
AutoReq:      no
AutoReqProv:  no

%description
    The Sun Grid Engine (SGE) project is an Open Source community effort
    to facilitate the adoption of distributed computing solutions. It
    provides enabling distributed resource management software for wide
    ranging requirements from compute farms to grid computing.

%track
    prog sge = {
        version   = %{V_area}-%{V_dist}
        url       = http://gridengine.sunsource.net/servlets/ProjectDocumentList
        regex     = documents/(\d+/\d+/sge-V__VER__)_TAG-src\.tar\.gz
        transform = "s/^(.*)\/sge-V(.*)/$1-$2/; $_"
    }

%prep
    %setup -q -n gridengine/source
    %patch -p0

%build
    #   set configuration
    ( echo "set OPENSSL_HOME = %{l_prefix}"
      echo "set BERKELEYDB_HOME = %{l_prefix}"
      echo "set BDB_INCLUDE_SUBDIR = "
      echo "set BDB_LIB_SUFFIX = "
    ) >aimk.private
    export SGE_INPUT_CFLAGS="%{l_cflags -O}"
    aimk_flags="-gcc -no-remote -no-java -no-jni -no-qmon"

    #   build sge_depend tool
    %{l_prefix}/bin/tcsh aimk $aimk_flags -only-depend

    #   create dependencies
    ./scripts/zerodepend
    %{l_prefix}/bin/tcsh aimk $aimk_flags depend

    #   build core system
    %{l_prefix}/bin/tcsh aimk $aimk_flags -only-core

    #   build manual pages
    %{l_prefix}/bin/tcsh aimk $aimk_flags -man

%install
    #   create installation hierarchy
    rm -rf $RPM_BUILD_ROOT
    export SGE_ROOT=$RPM_BUILD_ROOT%{l_prefix}/libexec/sge
    %{l_shtool} mkdir -f -p -m 755 $SGE_ROOT

    #   install system
    arch="`dist/util/arch`"
    ./scripts/distinst -local -noexit -allall -noopenssl -nobdb $arch </dev/null

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.sge} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   adjust installation hierarchy
    mv  $RPM_BUILD_ROOT%{l_prefix}/libexec/sge/man \
        $RPM_BUILD_ROOT%{l_prefix}/man
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    mv  $RPM_BUILD_ROOT%{l_prefix}/libexec/sge/bin/$arch/* \
        $RPM_BUILD_ROOT%{l_prefix}/bin/
    rmdir $RPM_BUILD_ROOT%{l_prefix}/libexec/sge/bin/$arch
    %{l_shtool} mkln -s \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/sge/bin/$arch
    mv  $RPM_BUILD_ROOT%{l_prefix}/libexec/sge/utilbin/$arch/* \
        $RPM_BUILD_ROOT%{l_prefix}/bin/
    rmdir $RPM_BUILD_ROOT%{l_prefix}/libexec/sge/utilbin/$arch
    %{l_shtool} mkln -s \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/sge/utilbin/$arch

    #   strip down installation files
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/libexec/sge/catman 2>&1 || true
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    #   after upgrade, restart service
    if [ $1 -eq 1 ]; then
        : # FIXME: run "inst_sge"??
    elif [ $1 -eq 2 ]; then
        eval `%{l_rc} sge status 2>/dev/null`
        [ ".$sge_active" = .yes ] && %{l_rc} sge restart
    fi
    exit 0

%preun
    #   before erase, stop service and remove log files
    [ $1 -eq 0 ] || exit 0
    %{l_rc} sge stop 2>/dev/null
    exit 0

