##
##  openjade.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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
Name:         openjade
Summary:      Document Style Semantics and Specification Language (DSSSL) Processor
URL:          http://openjade.sourceforge.net/
Vendor:       James Clark
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        SGML
License:      GPL
Version:      1.3.2
Release:      20040524

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/openjade/openjade-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, perl, make
PreReq:       OpenPKG, openpkg >= 20040130, sgml
BuildPreReq:  gettext, opensp
PreReq:       gettext, opensp
AutoReq:      no
AutoReqProv:  no

%description
    OpenJade is James Clark's implementation of DSSSL -- Document
    Style Semantics and Specification Language -- an ISO standard for
    formatting SGML (and XML) documents.

%track
    prog openjade = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/openjade/
        regex     = openjade-(\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e 's; config \($srcdir/config\); \1;' \
        configure

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --srcdir=$RPM_BUILD_DIR/openjade-%{version} \
        --datadir=%{l_prefix}/share/sgml/openjade \
        --enable-default-catalog=%{l_prefix}/share/sgml/catalog \
        --enable-default-search-path=%{l_prefix}/share/sgml \
        --enable-spincludedir=%{l_prefix}/include/OpenSP \
        --enable-splibdir=%{l_prefix}/lib \
        --enable-http \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib \
        $RPM_BUILD_ROOT%{l_prefix}/share/sgml/openjade
    ( PATH=".:$PATH"
      %{l_make} %{l_mflags} install \
          prefix=$RPM_BUILD_ROOT%{l_prefix} \
          exec_prefix=$RPM_BUILD_ROOT%{l_prefix} \
          datadir=$RPM_BUILD_ROOT%{l_prefix}/share/sgml/openjade
    ) || exit $?
    %{l_shtool} install -c -m 644 \
        dsssl/* $RPM_BUILD_ROOT%{l_prefix}/share/sgml/openjade/
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/sgml/openjade/ChangeLog
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/share/sgml'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post
    if [ $1 -eq 1 ]; then
        $RPM_INSTALL_PREFIX/bin/sgmlcatalog \
            -P "-//James Clark//DTD DSSSL Flow Object Tree//EN" \
            -P "ISO/IEC 10179:1996//DTD DSSSL Architecture//EN" \
            -P "-//James Clark//DTD DSSSL Style Sheet//EN" \
            -P "-//OpenJade//DTD DSSSL Style Sheet//EN" \
            -S "builtins.dsl" \
            -i openjade
    fi

%preun
    if [ $1 -eq 0 ]; then
        $RPM_INSTALL_PREFIX/bin/sgmlcatalog \
            -d openjade
    fi

