##
##  postgresql-postgis.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         postgresql-postgis
Summary:      PostgreSQL Extension: PostGIS
URL:          http://postgis.net/
Vendor:       Paul Ramsey et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      GPL
Version:      2.4.2
Release:      20171116

#   list of sources
Source0:      http://download.osgeo.org/postgis/source/postgis-%{version}.tar.gz
Patch0:       postgresql-postgis.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, gcc::with_cxx = yes, flex, bison, perl
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  postgresql, libiconv, libxml, libxslt, geos, proj
PreReq:       postgresql, libiconv, libxml, libxslt, geos, proj

%description
    PostGIS is a spatial database extender for PostgreSQL
    object-relational database. It adds support for geographic objects
    allowing location queries to be run in SQL.

%track
    prog postgresql-postgis = {
        version   = %{version}
        url       = http://postgis.net/source/
        regex     = postgis-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n postgis-%{version}
    %patch -p0

%build
    sh autogen.sh
    CC="%{l_cc} %{l_cflags -O} %{l_cppflags}" \
    CXX="%{l_cxx} %{l_cxxflags -O} %{l_cppflags}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_cppflags}" \
    LIBS="-lgeos_c -lgeos -lstdc++" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-geosconfig=%{l_prefix}/bin/geos-config \
        --without-raster
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

