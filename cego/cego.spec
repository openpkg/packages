##
##  cego.spec -- OpenPKG RPM Package Specification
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

#   FIXME: rse: seems to have problems during building if old version is still installed

#   package version
%define       V_base  1.1.6
%define       V_xml   1.0.11
%define       V_cego  2.0.3
%define       V_jdbc  1.2.5

#   package information
Name:         cego
Summary:      Relational Database Management System (RDBMS)
URL:          http://www.lemke-it.com/opensource.html
Vendor:       Björn Lemke
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Database
License:      GPL
Version:      %{V_cego}
Release:      20071202

#   package options
%option       with_jdbc   no

#   list of sources
Source0:      http://www.lemke-it.com/base-%{V_base}.tar.gz
Source1:      http://www.lemke-it.com/xml-%{V_xml}.tar.gz
Source2:      http://www.lemke-it.com/cego-%{V_cego}.tar.gz
Source3:      http://www.lemke-it.com/cegojdbc-%{V_jdbc}.jar
Patch0:       cego.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, gcc, gcc::with_cxx = yes, make
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  readline, ncurses
PreReq:       readline, ncurses
%if "%{with_jdbc}" == "yes"
PreReq:       java, JAVA-JDK
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Cego is a Relational Database Management System (RDBMS). Cego
    supports transactional SQL query requests in a multithreaded
    architecture. For high availablility requirements, Cego supports a
    database shadowing feature. Several compute nodes can be defined in
    a Cego database configuration, where each node is able to manage a
    number of so called table sets. For each tableset, a backup node
    can be defined, which runs is recover mode for the corresponding
    tableset. If required, the tableset can be switched to the backup
    node and this node gets the active node for the tableset.

%track
    prog cego:base = {
        version   = %{V_base}
        url       = http://www.lemke-it.com/opensource.html
        regex     = base-(__VER__)\.tar\.gz
    }
    prog cego:xml = {
        version   = %{V_xml}
        url       = http://www.lemke-it.com/opensource.html
        regex     = xml-(__VER__)\.tar\.gz
    }
    prog cego:cego = {
        version   = %{V_cego}
        url       = http://www.lemke-it.com/opensource.html
        regex     = cego-(__VER__)\.tar\.gz
    }
    prog cego:jdbc = {
        version   = %{V_jdbc}
        url       = http://www.lemke-it.com/opensource.html
        regex     = cegojdbc-(__VER__)\.jar
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %patch -p0

%build
    ( cd base
      export CC="%{l_cc}"
      export CXX="%{l_cxx}"
      export CFLAGS="%{l_cflags -O}"
      export CXXFLAGS="%{l_cxxflags -O}"
      export CPPFLAGS="%{l_cppflags}"
      export LDFLAGS="%{l_ldflags}"
      ./configure \
          --prefix=%{l_prefix}
      %{l_make} %{l_mflags -O}
    ) || exit $?
    ( cd xml
      export CC="%{l_cc}"
      export CXX="%{l_cxx}"
      export CFLAGS="%{l_cflags -O}"
      export CXXFLAGS="%{l_cxxflags -O}"
      export CPPFLAGS="%{l_cppflags} -I`pwd`/../base/src"
      export LDFLAGS="%{l_ldflags} -L`pwd`/../base/src"
      ./configure \
          --prefix=%{l_prefix}
      %{l_make} %{l_mflags -O}
    ) || exit $?
    ( cd cego
      export CC="%{l_cc}"
      export CXX="%{l_cxx}"
      export CFLAGS="%{l_cflags -O}"
      export CXXFLAGS="%{l_cxxflags -O}"
      export CPPFLAGS="%{l_cppflags} -I`pwd`/../base/src -I`pwd`/../xml/src"
      export LDFLAGS="%{l_ldflags} -L`pwd`/../base/src -L`pwd`/../xml/src"
      export LIBS=""
      case "%{l_platform -t}" in
          *-linux*   ) LIBS="$LIBS -lcrypt" ;;
          *-freebsd* ) LIBS="$LIBS -lcrypt" ;;
          *-netbsd*  ) LIBS="$LIBS -lcrypt" ;;
      esac
      ./configure \
          --prefix=%{l_prefix}
      %{l_make} %{l_mflags -O}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib \
        $RPM_BUILD_ROOT%{l_prefix}/include/cego
    ( cd base
      %{l_make} %{l_mflags} install PREFIX=$RPM_BUILD_ROOT%{l_prefix}
    ) || exit $?
    ( cd xml
      %{l_make} %{l_mflags} install PREFIX=$RPM_BUILD_ROOT%{l_prefix}
    ) || exit $?
    ( cd cego
      %{l_make} %{l_mflags} install PREFIX=$RPM_BUILD_ROOT%{l_prefix}
    ) || exit $?
%if "%{with_jdbc}" == "yes"
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/cego
    %{l_shtool} install -c -m 644 \
        %{SOURCE cegojdbc-%{V_jdbc}.jar} \
        $RPM_BUILD_ROOT%{l_prefix}/lib/cego/cego.jar
%endif
    mv $RPM_BUILD_ROOT%{l_prefix}/include/*.h \
       $RPM_BUILD_ROOT%{l_prefix}/include/cego/
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

