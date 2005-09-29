##
##  python.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2005 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         python
Summary:      The Python Programming Language
URL:          http://www.python.org/
Vendor:       Guido van Rossum
Packager:     OpenPKG
Distribution: OpenPKG
Class:        BASE
Group:        Language
License:      GPL
Version:      2.4.2
Release:      20050929

#   package options
%option       with_readline      no
%option       with_db            no
%option       with_dbm           no
%option       with_curses        no
%option       with_bzip2         no
%option       with_xml           no
%option       with_tkinter       no
%option       with_locale        no
%option       with_ssl           no

#   list of sources
Source0:      ftp://ftp.python.org/pub/python/%{version}/Python-%{version}.tar.bz2
Patch0:       python.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc
PreReq:       OpenPKG, openpkg >= 20040130, gcc
BuildPreReq:  zlib
PreReq:       zlib
%if "%{with_readline}" == "yes"
BuildPreReq:  readline
PreReq:       readline
%endif
%if "%{with_db}" == "yes"
BuildPreReq:  db
PreReq:       db
%endif
%if "%{with_dbm}" == "yes"
BuildPreReq:  gdbm::with_ndbm = yes
PreReq:       gdbm::with_ndbm = yes
%endif
%if "%{with_curses}" == "yes"
BuildPreReq:  ncurses
PreReq:       ncurses
%endif
%if "%{with_bzip2}" == "yes"
BuildPreReq:  bzip2
PreReq:       bzip2
%endif
%if "%{with_xml}" == "yes"
BuildPreReq:  expat
PreReq:       expat
%endif
%if "%{with_tkinter}" == "yes"
BuildPreReq:  tcl
PreReq:       tcl
%endif
%if "%{with_locale}" == "yes"
BuildPreReq:  gettext, libiconv
PreReq:       gettext, libiconv
%endif
%if "%{with_ssl}" == "yes"
BuildPreReq:  openssl
PreReq:       openssl
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Python is an interpreted, interactive, object-oriented programming
    language. Python combines remarkable power with very clear syntax.
    It has modules, classes, exceptions, very high level dynamic data
    types, and dynamic typing. There are interfaces to many system calls
    and libraries, as well as to various windowing systems (X11, Motif,
    Tk, Mac, MFC). New built-in modules are easily written in C or C++.
    Python is also usable as an extension language for applications that
    need a programmable interface.

%track
    prog python = {
        version   = %{version}
        url       = ftp://ftp.python.org/pub/python/
        regex     = (\d+(\.\d+)+)
        url       = ftp://ftp.python.org/pub/python/__NEWVER__/
        regex     = Python-(\d+(\.\d+)+)\.tar\.bz2
    }

%prep
    %setup -q -n Python-%{version}
    %patch -p0
    %{l_shtool} subst \
        -e 's;-O3;-O2;g' \
        -e 's;\(SunOS.*case \)\$CC\( in\);\1gcc\2;' \
        configure
    %{l_shtool} subst \
        -e 's;add_dir_to_list(self\.compiler\.library_dirs, ./usr/local/lib.);;' \
        -e 's;add_dir_to_list(self\.compiler\.include_dirs, ./usr/local/include.);;' \
        -e 's;./usr/local/BerkeleyDB[0-9.]*/lib.,;;g' \
        -e 's;./usr/local/BerkeleyDB[0-9.]*/include.,;;g' \
        -e 's;./usr/local/lib.,;;g' \
        -e 's;./usr/local/include/db[0-9]*.,;;g' \
        -e 's;./usr/local/ssl/lib.,;;g' \
        -e 's;./usr/local/ssl/include.,;;g' \
        setup.py
    %{l_shtool} subst \
        -e 's;altinstall bininstall maninstall;altinstall maninstall;' \
        -e 's;python$(VERSION);python;g' \
        Makefile.pre.in
    %{l_shtool} subst \
        -e 's;\(lib/python"\) *VERSION;\1;g' \
        Modules/getpath.c
    %{l_shtool} subst -q \
        -e 's;\+ *sys\.version\[:3\];;g' \
        -e 's;\+ *get_python_version();;g' \
        Lib/*.py Lib/*/*.py Lib/*/*/*.py
    %{l_shtool} subst \
        -e 's;python\$py_version_short;python;g' \
        Lib/distutils/command/install.py

%build
    echo "" >config.cache
    libs=""
%if "%{with_dbm}" == "yes"
    libs="$libs -lndbm -lgdbm"
%endif
%if "%{with_locale}" == "yes"
    echo 'ac_cv_lib_intl_textdomain=yes' >>config.cache
    %{l_shtool} subst -s \
        -e 's/locale_libs =.*intl.*/locale_libs = ["intl", "iconv"]/' \
        setup.py
%endif
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    LDFLAGS="%{l_ldflags} $libs" \
    ./configure \
        --cache-file=./config.cache \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ln $RPM_BUILD_ROOT%{l_prefix}/lib/python/config/libpython*.a \
       $RPM_BUILD_ROOT%{l_prefix}/lib/python/config/libpython.a
    rm -f  $RPM_BUILD_ROOT%{l_prefix}/bin/smtpd.py
    rm -f  $RPM_BUILD_ROOT%{l_prefix}/bin/idle
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/python/test
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

