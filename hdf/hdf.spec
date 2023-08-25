##
##  hdf.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2023 OpenPKG Project <http://openpkg.org/>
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
%define       V_major  5
%define       V_base   1.14
%define       V_minor  1.14.2
%define       V_subdir 1_14_2

#   package information
Name:         hdf
Summary:      Hierarchical Data Format
URL:          http://www.hdfgroup.org/
Vendor:       NCSA, The HDF Group
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Libraries
License:      Open Source
Version:      %{V_major}.%{V_minor}
Release:      20230825

#   list of sources
Source0:      https://hdf-wordpress-1.s3.amazonaws.com/wp-content/uploads/manual/HDF%{V_major}/HDF%{V_major}_%{V_subdir}/src/hdf%{V_major}-%{V_minor}.tar.bz2
Patch0:       hdf.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, make, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  zlib
PreReq:       zlib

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
        url       = https://www.hdfgroup.org/downloads/hdf5/source-code/
        regex     = HDF%{V_major}-(\d+\.\d+\.\d+)
    }

%prep
    %setup -q -n hdf%{V_major}-%{V_minor}
    %patch -p0

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --enable-hl \
        --enable-cxx \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix}
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/doc
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/hdf5_examples
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

