##
##  data-isocodes.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_opkg   0.57
%define       V_dist   0.57
%define       V_subdir 0.57

#   package information
Name:         data-isocodes
Summary:      Data: ISO Abbreviation Codes
URL:          http://www.openpkg.org/
Vendor:       OpenPKG
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Data
License:      Open Source
Version:      %{V_opkg}
Release:      20061023

#   list of sources
Source0:      http://ftp.debian.org/debian/pool/main/i/iso-codes/iso-codes_%{V_dist}.orig.tar.gz
Patch0:       data-isocodes.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, python
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    This data collection packages provides data files for:
    - ISO-3166-1 Country Codes
    - ISO-3166-2 Country Subdivision Codes
    - ISO-639-2  Language Codes
    - ISO-639-3  Language Subdivision Codes
    - ISO-4217   Currency Codes

%track
    prog data-isocodes = {
        version   = %{V_dist}
        url       = http://ftp.debian.org/debian/pool/main/i/iso-codes/
        regex     = iso-codes_(__VER__)(\.orig)?\.tar\.gz
    }

%prep
    %setup -q -n iso-codes-%{V_subdir}
    %patch -p0

%build
    ( cd iso_3166
      python iso3166tab.py iso_3166.xml | LC_ALL=C sort >iso_3166.tab
      python iso3166tab.py iso_3166_2/iso_3166_2.xml | LC_ALL=C sort >iso_3166_2/iso_3166_2.tab
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/share/data-isocodes
    %{l_shtool} install -c \
        notes/iso-3166.tab \
        $RPM_BUILD_ROOT%{l_prefix}/share/data-isocodes/iso-3166-1.txt
    %{l_shtool} install -c \
        iso_3166/iso_3166.xml \
        $RPM_BUILD_ROOT%{l_prefix}/share/data-isocodes/iso-3166-1.xml
    %{l_shtool} install -c \
        iso_3166/iso_3166_2/iso_3166_2.tab \
        $RPM_BUILD_ROOT%{l_prefix}/share/data-isocodes/iso-3166-2.txt
    %{l_shtool} install -c \
        iso_3166/iso_3166_2/iso_3166_2.xml \
        $RPM_BUILD_ROOT%{l_prefix}/share/data-isocodes/iso-3166-2.xml
    %{l_shtool} install -c \
        iso_4217/iso_4217.xml \
        $RPM_BUILD_ROOT%{l_prefix}/share/data-isocodes/iso-4217.xml
    %{l_shtool} install -c \
        iso_639/iso_639.xml \
        $RPM_BUILD_ROOT%{l_prefix}/share/data-isocodes/iso-639-1.xml
    %{l_shtool} install -c \
        iso_639/iso_639_3/iso_639_3.xml \
        $RPM_BUILD_ROOT%{l_prefix}/share/data-isocodes/iso-639-3.xml
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

