##
##  hdf.spec -- OpenPKG RPM Specification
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
%define       V_major 5
%define       V_minor 1.6.3

#   package information
Name:         hdf
Summary:      Hierarchical Data Format
URL:          http://hdf.ncsa.uiuc.edu/HDF5/
Vendor:       NCSA
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        System
License:      Open Source
Version:      %{V_major}.%{V_minor}
Release:      20050108

#   list of sources
Source0:      ftp://ftp.ncsa.uiuc.edu/HDF/HDF5/current/src/hdf%{V_major}-%{V_minor}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  zlib
PreReq:       zlib
AutoReq:      no
AutoReqProv:  no

%description
    HDF5 is a general purpose library and file format for storing
    scientific data. HDF5 can store two primary objects: datasets and
    groups. A dataset is essentially a multidimensional array of data
    elements, and a group is a structure for organizing objects in an
    HDF5 file. Using these two basic objects, one can create and store
    almost any kind of scientific data structure, such as images, arrays
    of vectors, and structured and unstructured grids. You can also mix
    and match them in HDF5 files according to your needs.

%track
    prog hdf = {
        version   = %{V_minor}
        url       = ftp://ftp.ncsa.uiuc.edu/HDF/HDF5/current/src/
        regex     = hdf%{V_major}-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n hdf%{V_major}-%{V_minor}

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix}
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/doc
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

