##
##  netcdf.spec -- OpenPKG RPM Specification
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
%define       V_major 3.6.0
%define       V_minor p1

#   package information
Name:         netcdf
Summary:      Network Common Data Format
URL:          http://my.unidata.ucar.edu/content/software/netcdf/
Vendor:       NASA, Unidata
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        System
License:      Open Source
Version:      %{V_major}%{V_minor}
Release:      20050323

#   list of sources
Source0:      ftp://ftp.unidata.ucar.edu/pub/netcdf/netcdf-%{V_major}-%{V_minor}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    NetCDF (Network Common Data Form) is an interface for array-oriented
    data access and a library that provides an implementation of the
    interface. The NetCDF library also defines a machine-independent
    format for representing scientific data. Together, the interface,
    library, and format support the creation, access, and sharing of
    scientific data.

%track
    prog netcdf = {
        version   = %{version}
        url       = ftp://ftp.unidata.ucar.edu/pub/netcdf/
        regex     = netcdf-(\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -n netcdf-%{V_major}-%{V_minor}/src

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} subst \
        -e 's;ln -s;ln;g' \
        rules.make
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix}
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/man/man3f
    rm -f  $RPM_BUILD_ROOT%{l_prefix}/man/man3/*.3f
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

