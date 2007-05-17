##
##  darcs.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         darcs
Summary:      Distributed Revision Control System
URL:          http://darcs.net/
Vendor:       David Roundy
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        SCM
License:      GPL/LGPL
Version:      1.0.9rc3
Release:      20070517

#   package options
%option       with_git  no

#   list of sources
Source0:      http://darcs.net/darcs-%{version}.tar.gz
Patch0:       darcs.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, ghc
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  curl, openssl, zlib, ncurses
PreReq:       curl, openssl, zlib, ncurses
%if "%{with_git}" == "yes"
BuildPreReq:  git
PreReq:       git
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Darcs is a distributed, interactive and smart revision control
    system. Darcs is based on a unique algebra of patches and allows
    so-called "spontaneous branches".

%track
    prog darcs = {
        version   = %{version}
        url       = http://abridgegame.org/darcs/
        regex     = darcs-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --enable-color \
        --with-libcurl \
%if "%{with_git}" == "yes"
        --enable-git \
        --with-git-includes="%{l_cppflags}" \
%else
        --disable-git \
%endif
        --with-curses \
        --without-wx \
        --without-docs \
        --with-static-libs
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install installserver DESTDIR=$RPM_BUILD_ROOT
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/darcs/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

