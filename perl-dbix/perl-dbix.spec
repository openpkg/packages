##
##  perl-dbix.spec -- OpenPKG RPM Specification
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

#   versions of individual parts
%define       V_perl                         5.8.5
%define       V_dbix_dbschema                0.23
%define       V_dbix_datasource              0.02
%define       V_dbix_searchbuilder           1.11
%define       V_dbix_dwiw                    0.41
%define       V_dbix_ha                      0.61
%define       V_dbix_anydbd                  2.01
%define       V_dbix_sqlengine               0.028
%define       V_dbix_simple                  1.25

#   package information
Name:         perl-dbix
Summary:      High Level Perl Modules on top of DBI
URL:          http://www.cpan.org/
Vendor:       Perl Community
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Language
License:      GPL/Artistic
Version:      %{V_perl}
Release:      20040918

#   list of sources
Source0:      http://www.cpan.org/modules/by-module/DBIx/DBIx-DBSchema-%{V_dbix_dbschema}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/DBIx/DBIx-DataSource-%{V_dbix_datasource}.tar.gz
Source2:      http://www.cpan.org/modules/by-module/DBIx/DBIx-SearchBuilder-%{V_dbix_searchbuilder}.tar.gz
Source3:      http://www.cpan.org/modules/by-module/DBIx/DBIx-DWIW-%{V_dbix_dwiw}.tar.gz
Source4:      http://www.cpan.org/modules/by-module/DBIx/DBIx-HA-%{V_dbix_ha}.tar.gz
Source5:      http://www.cpan.org/modules/by-module/DBIx/DBIx-AnyDBD-%{V_dbix_anydbd}.tar.gz
Source6:      http://www.cpan.org/modules/by-module/DBIx/DBIx-SQLEngine-%{V_dbix_sqlengine}.tar.gz
Source7:      http://www.cpan.org/modules/by-module/DBIx/DBIx-Simple-%{V_dbix_simple}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl >= %{V_perl}, perl-openpkg >= %{V_perl}-20040126
PreReq:       OpenPKG, openpkg >= 20040130, perl >= %{V_perl}
BuildPreReq:  perl-dbi, perl-util, perl-sys
PreReq:       perl-dbi, perl-util, perl-sys
AutoReq:      no
AutoReqProv:  no

%description
    Various modules for using the DBI API of Perl:
    - DBIx::DBSchema (%{V_dbix_dbschema})
    - DBIx::DataSource (%{V_dbix_datasource})
    - DBIx::SearchBuilder (%{V_dbix_searchbuilder})
    - DBIx::DWIW (%{V_dbix_dwiw})
    - DBIx::HA (%{V_dbix_ha})
    - DBIx::AnyDBD (%{V_dbix_anydbd})
    - DBIx::SQLEngine (%{V_dbix_sqlengine})
    - DBIx::Simple (%{V_dbix_simple})

%track
    prog perl-dbix:DBIx-DataSource = {
        version   = %{V_dbix_datasource}
        url       = http://www.cpan.org/modules/by-module/DBIx/
        regex     = DBIx-DataSource-(__VER__)\.tar\.gz
    }
    prog perl-dbix:DBIx-DBSchema = {
        version   = %{V_dbix_dbschema}
        url       = http://www.cpan.org/modules/by-module/DBIx/
        regex     = DBIx-DBSchema-(__VER__)\.tar\.gz
    }
    prog perl-dbix:DBIx-SearchBuilder = {
        version   = %{V_dbix_searchbuilder}
        url       = http://www.cpan.org/modules/by-module/DBIx/
        regex     = DBIx-SearchBuilder-(__VER__)\.tar\.gz
    }
    prog perl-dbix:DBIx-DWIW = {
        version   = %{V_dbix_dwiw}
        url       = http://www.cpan.org/modules/by-module/DBIx/
        regex     = DBIx-DWIW-(__VER__)\.tar\.gz
    }
    prog perl-dbix:DBIx-HA = {
        version   = %{V_dbix_ha}
        url       = http://www.cpan.org/modules/by-module/DBIx/
        regex     = DBIx-HA-(__VER__)\.tar\.gz
    }
    prog perl-dbix:DBIx-AnyDBD = {
        version   = %{V_dbix_anydbd}
        url       = http://www.cpan.org/modules/by-module/DBIx/
        regex     = DBIx-AnyDBD-(__VER__)\.tar\.gz
    }
    prog perl-dbix:DBIx-SQLEngine = {
        version   = %{V_dbix_sqlengine}
        url       = http://www.cpan.org/modules/by-module/DBIx/
        regex     = DBIx-SQLEngine-(__VER__)\.tar\.gz
    }
    prog perl-dbix:DBIx-Simple = {
        version   = %{V_dbix_simple}
        url       = http://www.cpan.org/modules/by-module/DBIx/
        regex     = DBIx-Simple-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %setup -q -T -D -a 3
    %setup -q -T -D -a 4
    %setup -q -T -D -a 5
    %setup -q -T -D -a 6
    %setup -q -T -D -a 7

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_prefix}/bin/perl-openpkg prepare
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE0}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE1}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE2}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE3}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE4}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE5}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE6}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE7}  configure build install
    %{l_prefix}/bin/perl-openpkg -F perl-openpkg-files fixate cleanup
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} `cat perl-openpkg-files`

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

