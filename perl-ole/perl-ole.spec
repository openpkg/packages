##
##  perl-ole.spec -- OpenPKG RPM Specification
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
%define       V_perl                          5.8.5
%define       V_ole_storage                   0.386
%define       V_ole_storage_light             0.13
%define       V_spreadsheet_writeexcel        2.03
%define       V_spreadsheet_parseexcel        0.2603
%define       V_spreadsheet_parseexcel_simple 1.01

#   package information
Name:         perl-ole
Summary:      Perl Modules for use with OLE Documents
URL:          http://www.cpan.org/
Vendor:       Perl Community
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Language
License:      GPL/Artistic
Version:      %{V_perl}
Release:      20040811

#   list of sources
Source0:      http://www.cpan.org/modules/by-module/OLE/OLE-Storage-%{V_ole_storage}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/OLE/OLE-Storage_Lite-%{V_ole_storage_light}.tar.gz
Source2:      http://www.cpan.org/modules/by-module/Spreadsheet/Spreadsheet-WriteExcel-%{V_spreadsheet_writeexcel}.tar.gz
Source3:      http://www.cpan.org/modules/by-module/Spreadsheet/Spreadsheet-ParseExcel-%{V_spreadsheet_parseexcel}.tar.gz
Source4:      http://www.cpan.org/modules/by-module/Spreadsheet/Spreadsheet-ParseExcel-Simple-%{V_spreadsheet_parseexcel_simple}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl >= %{V_perl}, perl-openpkg >= %{V_perl}-20040126
PreReq:       OpenPKG, openpkg >= 20040130, perl >= %{V_perl}
BuildPreReq:  perl-parse, perl-util
PreReq:       perl-parse, perl-util
AutoReq:      no
AutoReqProv:  no

%description
    Perl modules for use with OLE documents:
    - OLE::Storage (%{V_ole_storage})
    - OLE::Storage::Light (%{V_ole_storage_light})
    - Spreadsheet::WriteExcel (%{V_spreadsheet_writeexcel})
    - Spreadsheet::ParseExcel (%{V_spreadsheet_parseexcel})
    - Spreadsheet::ParseExcel::Simple (%{V_spreadsheet_parseexcel_simple})

%track
    prog perl-ole:OLE-Storage = {
        version   = %{V_ole_storage}
        url       = http://www.cpan.org/modules/by-module/OLE/
        regex     = OLE-Storage-(__VER__)\.tar\.gz
    }
    prog perl-ole:OLE-Storage-Lite = {
        version   = %{V_ole_storage_light}
        url       = http://www.cpan.org/modules/by-module/OLE/
        regex     = OLE-Storage_Lite-(__VER__)\.tar\.gz
    }
    prog perl-ole:Spreadsheet-ParseExcel = {
        version   = %{V_spreadsheet_parseexcel}
        url       = http://www.cpan.org/modules/by-module/Spreadsheet/
        regex     = Spreadsheet-ParseExcel-(__VER__)\.tar\.gz
    }
    prog perl-ole:Spreadsheet-ParseExcel-Simple = {
        version   = %{V_spreadsheet_parseexcel_simple}
        url       = http://www.cpan.org/modules/by-module/Spreadsheet/
        regex     = Spreadsheet-ParseExcel-Simple-(__VER__)\.tar\.gz
    }
    prog perl-ole:Spreadsheet-WriteExcel = {
        version   = %{V_spreadsheet_writeexcel}
        url       = http://www.cpan.org/modules/by-module/Spreadsheet/
        regex     = Spreadsheet-WriteExcel-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %setup -q -T -D -a 3
    %setup -q -T -D -a 4

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_prefix}/bin/perl-openpkg prepare
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE0}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE1}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE2}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE3}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE4}  configure build install
    %{l_prefix}/bin/perl-openpkg -F perl-openpkg-files fixate cleanup
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} `cat perl-openpkg-files`

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

