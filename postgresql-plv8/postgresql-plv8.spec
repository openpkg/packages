##
##  postgresql-plv8.spec -- OpenPKG RPM Package Specification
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
Name:         postgresql-plv8
Summary:      PostgreSQL Extension: PL/v8
URL:          https://github.com/plv8/plv8
Vendor:       PLV8JS Development Group
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      MIT
Version:      1.4.4
Release:      20150816

#   list of sources
Source0:      http://api.pgxn.org/dist/plv8/%{version}/plv8-%{version}.zip
Patch0:       postgresql-plv8.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20140101
BuildPreReq:  postgresql, v8b316
PreReq:       postgresql, v8b316

%description
    This is a PostgreSQL extension providing the V8 JavaScript Engine
    in the form of PL/v8, a trusted procedural language that is safe to
    use, fast to run and easy to develop.

%track
    prog postgresql-v8 = {
        version   = %{version}
        url       = https://github.com/plv8/plv8/releases
        regex     = plv8-(__VER__)\.zip
    }

%prep
    %setup -q -n plv8-%{version}
    %patch -p0

%build
    flags="$flags CUSTOM_CC=\"%{l_cxx} -std=c++11 %{l_cxxflags -O}\""
    flags="$flags CPPFLAGS=\"%{l_cppflags v8b316 .}\" LDFLAGS=\"%{l_ldflags v8b316 .}\""
    flags="$flags DISABLE_DIALECT=1"
    eval %{l_make} %{l_mflags} $flags
    eval %{l_make} %{l_mflags} $flags plv8.so
    cp plv8--*.sql plv8.sql

%install
    %{l_make} %{l_mflags} install DESTDIR="$RPM_BUILD_ROOT"
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

