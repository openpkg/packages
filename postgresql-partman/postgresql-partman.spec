##
##  postgresql-partman.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2024 OpenPKG Project <http://openpkg.org/>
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
Name:         postgresql-partman
Summary:      PostgreSQL Extension: Partition Manager
URL:          https://github.com/keithf4/pg_partman
Vendor:       OmniTI & Crunchy Data Solutions
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      BSD
Version:      4.6.0
Release:      20211008

#   list of sources
Source0:      https://github.com/keithf4/pg_partman/archive/v%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, python, python-db, python-db::with_pgsql = yes
BuildPreReq:  postgresql
PreReq:       postgresql

%description
    This is a PostgreSQL extension to create and manage both time-based
    and serial-based table partition sets. Native partitioning
    in PostgreSQL 10 is supported. Note that all the features of
    trigger-based partitioning are not yet supported in native, but
    performance in both reads & writes is significantly better.

%track
    prog postgresql-partman = {
        version   = %{version}
        url       = https://github.com/keithf4/pg_partman/releases
        regex     = v(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n pg_partman-%{version}

%build
    %{l_make} %{l_mflags} \
        USE_PGXS=1 \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}" \
        CPPFLAGS="%{l_cppflags}" \
        LDFLAGS="%{l_ldflags}" \
        src/pg_partman_bgw.so
    %{l_shtool} subst \
        -e 's;#!/usr/bin/env python;%{l_prefix}/bin/python;' \
        bin/*.py

%install
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    for bin in `cd $RPM_BUILD_ROOT%{l_prefix}/bin; echo *`; do
        mv  $RPM_BUILD_ROOT%{l_prefix}/bin/$bin \
            $RPM_BUILD_ROOT%{l_prefix}/bin/`echo $bin | sed -e 's;^;partman-;' -e 's;_;-;g' -e 's;\.py$;;'`
    done
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/postgresql/extension/pg_partman--[12]*
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

