##
##  ddd.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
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
URL:          http://www.ddd.org/
Vendor:       Dorothea LÜTKEHAUS, Andreas ZELLER
Packager:     The OpenPKG Project
Distribution: OpenPKG [JUNK]
Group:        Development
License:      GPL
Version:      3.3.1
Release:      20030128

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/ddd/ddd-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030103, x11, gcc, lesstif, xpm, readline
PreReq:       OpenPKG, openpkg >= 20030103, x11, xterm
AutoReq:      no
AutoReqProv:  no

%description
    GNU DDD is a graphical front-end for command-line debuggers such
    as GDB, DBX, WDB, Ladebug, JDB, XDB, the Perl debugger, or the
    Python debugger. Besides 'usual' front-end features such as
    viewing source texts, DDD has become famous through its
    interactive graphical data display, where data structures
    are displayed as graphs.

%prep
    %setup -q

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure --prefix=/tmp/ddd --x-includes=/usr/X11R6/include --x-libraries=/usr/X11R6/lib --with-xpm-includes=/sw --with-motif-includes=/sw --with-motif-libraries=/sw --with-readline-libraries=/sw
    ./configure \
        --prefix=%{l_prefix} \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
        --with-xpm-includes=%{l_prefix} \
        --with-motif-includes=%{l_prefix} \
        --with-motif-libraries=%{l_prefix} \
        --with-readline-libraries=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

