##
##  gdbm.spec -- OpenPKG RPM Specification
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
Name:         gdbm
Summary:      GNU Database Library
URL:          http://www.gnu.org/software/gdbm/
Vendor:       FSF
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Database
License:      LGPL
Version:      1.8.3
Release:      20040207

#   package options
%option       with_ndbm    yes
%option       with_nofsync no

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/gdbm/gdbm-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    GNU dbm is a set of database routines that use extensible hashing.
    It works similar to the standard UNIX dbm routines.

%track
    prog gdbm = {
        version   = %{version}
        url       = ftp://ftp.gnu.org/gnu/gdbm/
        regex     = gdbm-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
%if "%{with_ndbm}" == "yes"
    %{l_shtool} subst -e 's;libgdbm_compat;libndbm;g' Makefile.in
%endif
%if "%{with_nofsync}" == "yes"
    %{l_shtool} subst -e 's;fsync;if (!dbf->fast_write) fsync;g' gdbmclose.c
%endif
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix} \
        BINOWN=`%{l_shtool} echo -e %u` \
        BINGRP=`%{l_shtool} echo -e %g`
%if "%{with_ndbm}" == "yes"
    %{l_make} %{l_mflags} install-compat \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix} \
        BINOWN=`%{l_shtool} echo -e %u` \
        BINGRP=`%{l_shtool} echo -e %g`
%endif
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

