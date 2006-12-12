##
##  pgfouine.spec -- OpenPKG RPM Package Specification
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
%define       V_pgfouine      0.7.2
%define       V_pgfouine_dir  1191

#   package information
Name:         pgfouine
Summary:      PostgreSQL Log Analyzer
URL:          http://pgfouine.projects.postgresql.org/
Vendor:       Guillaume Smet
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      GPL
Version:      %{V_pgfouine}
Release:      20061212

#   list of sources
Source0:      http://pgfoundry.org/frs/download.php/%{V_pgfouine_dir}/pgfouine-%{V_pgfouine}.tar.gz
Patch0:       pgfouine.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
PreReq:       php, php::with_gd = yes, php::with_pcre = yes
AutoReq:      no
AutoReqProv:  no

%description
    pgFouine is a PostgreSQL log analyzer designed to parse big log
    files with a low memory footprint. You can generate text or HTML
    reports containing aggregated information about the queries executed
    by your database.

%track
    prog pgfouine = {
        version   = %{V_pgfouine}.%{V_pgfouine_dir}
        url       = http://pgfouine.projects.postgresql.org/
        regex     = download.php/(\d+/pgfouine-(\d+(\.\d+)+))\.tar\.gz
        transform = "s/^(\\d+)\/pgfouine-(.+)$/$2.$1/; $_"

    }

%prep
    %setup -q
    sed <%{PATCH0} -e 's;@include_path@;%{l_prefix}/share/pgfouine;g' | %{l_patch} -p0 -b
    %{l_shtool} subst \
        -e 's;^#! /usr\(/bin/php \)\(-qC.*\)$;#!%{l_prefix}\1-dsafe_mode=off \2;' \
        pgfouine*.php

%build
    :

%install
    rm -rf $RPM_BUILD_ROOT

    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/share/pgfouine/include
    %{l_shtool} install -c -m 755 \
        pgfouine*.php \
        $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        version.php \
        $RPM_BUILD_ROOT%{l_prefix}/share/pgfouine/
    %{l_tar} cf - -C include/ . | \
        %{l_tar} xvf - -C $RPM_BUILD_ROOT%{l_prefix}/share/pgfouine/include/

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

