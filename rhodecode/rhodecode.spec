##
##  rhodecode.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2011 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_python            2.7
%define       V_rhodecode_version 1.1.8
%define       V_rhodecode_hash    c8974135732aa0ceb841cee6df66e29f089b4963
%define       V_rhodecode_subdir  c8974135732a

#   package information
Name:         rhodecode
Summary:      Mercurial Server
URL:          http://rhodecode.org/
Vendor:       Marcin Kuzminski
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        SCM
License:      GPL
Version:      %{V_rhodecode_version}
Release:      20110808

#   list of sources
Source0:      https://hg.rhodecode.org/rhodecode/archive/%{V_rhodecode_hash}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, python >= %{V_python}
PreReq:       OpenPKG, openpkg >= 20100101, python >= %{V_python}
BuildPreReq:  python-setup
BuildPreReq:  python-paste, python-db, python-db::with_sqlite = yes
PreReq:       python-paste, python-db, python-db::with_sqlite = yes

%description
    RhodeCode (formerly hg-app) is a Pylons framework based Mercurial
    repository browser/management tool with a built in push/pull server
    and full text search. It works on http/https and has a built in
    permission/authentication system with the ability to authenticate
    via LDAP.

%track
    prog rhodecode = {
        version   = %{V_rhodecode_version}
        url       = https://hg.rhodecode.org/rhodecode
        regex     = v(\d+\.\d+\.\d+)
    }

%prep
    %setup -q -n rhodecode-%{V_rhodecode_subdir}

%build
    %{l_prefix}/bin/python setup.py build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}
    %{l_prefix}/bin/python setup.py install \
        --skip-build \
        --root=$RPM_BUILD_ROOT \
        --prefix=%{l_prefix}
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

