##
##  ddd.spec -- OpenPKG RPM Specification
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
Name:         ddd
Summary:      GNU Data Display Debugger
URL:          http://www.gnu.org/software/ddd/
Vendor:       Dorothea Lütkehaus, Andreas Zeller
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Development
License:      GPL
Version:      3.3.9
Release:      20040625

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/ddd/ddd-%{version}.tar.gz
Patch0:       ddd.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, lesstif, xpm, readline, ncurses, gcc, flex
PreReq:       OpenPKG, openpkg >= 20040130, X11, lesstif, xpm, readline, ncurses, xterm
AutoReq:      no
AutoReqProv:  no

%description
    GNU DDD is a graphical front-end for command-line debuggers such as
    GDB, DBX, WDB, Ladebug, JDB, XDB, the Perl debugger, or the Python
    debugger. Besides 'usual' front-end features such as viewing source
    texts, DDD has become famous through its interactive graphical data
    display, where data structures are displayed as graphs.

%track
    prog ddd = {
        version   = %{version}
        url       = ftp://ftp.gnu.org/gnu/ddd/
        regex     = ddd-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    %{l_shtool} subst \
        -e 's;$(pkgdatadir)-@VERSION@;$(pkgdatadir);g' \
        -e 's;$(pkgdatadir)-$(VERSION);$(pkgdatadir);g' \
        `find . -type f -name Makefile.in -print`
    echo "ice_cv_have_iostate=yes" >config.cache
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O} -Wno-deprecated" \
    CPPFLAGS="%{l_cppflags ncurses}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --cache-file=./config.cache \
        --prefix=%{l_prefix} \
        --with-x \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
        --with-athena \
        --with-xpm-includes=%{l_prefix} \
        --with-motif-includes=%{l_prefix} \
        --with-motif-libraries=%{l_prefix} \
        --with-ncurses-libraries=%{l_prefix} \
        --with-readline-libraries=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

