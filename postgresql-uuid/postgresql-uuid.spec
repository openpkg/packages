##
##  postgresql-uuid.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2016 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         postgresql-uuid
Summary:      PostgreSQL Extension: UUID
URL:          http://www.postgresql.org/
Vendor:       PostgreSQL Group
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      BSD
Version:      9.5.1
Release:      20160212

#   list of sources
Source0:      ftp://ftp.postgresql.org/pub/source/v%{version}/postgresql-%{version}.tar.bz2

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101
PreReq:       OpenPKG, openpkg >= 20140101
BuildPreReq:  postgresql >= %{version}, uuid
PreReq:       postgresql >= %{version}, uuid

%description
    This is a PostgreSQL extension providing Universally Unique
    Identifier (UUID) functionality.

%track
    prog postgresql-uuid = {
        version   = %{version}
        url       = http://www.postgresql.org/ftp/source/
        regex     = v(\d+(\.\d+)+)
        url       = http://www.postgresql.org/ftp/source/v__NEWVER__/
        regex     = postgresql-(\d+(\.\d+)+)\.tar\.(bz2|gz)
    }

%prep
    %setup -q -n postgresql-%{version}

%build
    cd contrib/uuid-ossp
    %{l_make} %{l_mflags} \
        USE_PGXS=1 \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}" \
        CPPFLAGS="%{l_cppflags} -DHAVE_UUID_H -DHAVE_UUID_OSSP" \
        LDFLAGS="%{l_ldflags} -luuid" \
        uuid-ossp.so

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/postgresql \
        $RPM_BUILD_ROOT%{l_prefix}/share/postgresql/extension
    %{l_shtool} install -c -m 644 \
        contrib/uuid-ossp/uuid-ossp.so \
        $RPM_BUILD_ROOT%{l_prefix}/lib/postgresql/
    %{l_shtool} install -c -m 644 \
        contrib/uuid-ossp/uuid-ossp.control \
        contrib/uuid-ossp/uuid-ossp--1.0.sql \
        contrib/uuid-ossp/uuid-ossp--unpackaged--1.0.sql \
        $RPM_BUILD_ROOT%{l_prefix}/share/postgresql/extension/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

