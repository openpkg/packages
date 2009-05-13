##
##  ejs.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2009 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_base  0.9.9
%define       V_rev   1

#   package information
Name:         ejs
Summary:      Embedded JavaScript
URL:          http://www.ejscript.org/
Vendor:       Embedthis Software, LLC
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      GPL
Version:      %{V_base}.%{V_rev}
Release:      20090513

#   list of sources
Source0:      http://www.ejscript.org/software/ejs-src-%{V_base}-%{V_rev}.tar.gz
Patch0:       ejs.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823
AutoReq:      no
AutoReqProv:  no

%description
    Ejscript is a compact, fast and powerful implementation of
    JavaScript. It fully complies with the ECMAScript Edition 3
    specification, and adds enhancements such as modules, class
    declarations, optional typing, and a rich system library.

%track
    prog ejs = {
        version   = %{version}
        url       = http://www.ejscript.org/downloads/ejs/download.php
        regex     = ejs-src-(__VER__-\d+)\.tar\.gz
    }

%prep
    %setup -q -n ejs-%{V_base}
    %patch -p0
    cp -p build/make/make.LINUX build/make/make.FREEBSD

%build
    %{l_shtool} subst \
        -e 's;/bin/bash;%{l_bash};g' \
        -e 's;`bash;`%{l_bash};g' \
        configure \
        build/product.config \
        build/release.defaults \
        build/standard.defaults \
        build/bin/all-in-one \
        build/bin/bld \
        build/bin/fakePriv \
        build/bin/makeInstall \
        build/bin/makePackage \
        build/bin/makeProj \
        build/bin/makeVsProj \
        build/bin/makedep \
        build/bin/priv \
        build/config/config.* \
        build/make/Makefile.top \
        build/make/make.WIN \
        build/make/make.gcc \
        src/test/ejsTest.ksh \
        package/install.sh \
        package/uninstall.sh
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    %{l_bash} ./configure \
        --prefix=$RPM_BUILD_ROOT%{l_prefix} \
        --binDir=$RPM_BUILD_ROOT%{l_prefix}/bin \
        --manDir=$RPM_BUILD_ROOT%{l_prefix}/man \
        --search=%{l_prefix}/bin:%{l_prefix}/sbin:/bin:/sbin:/usr/bin:/usr/sbin
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

