##
##  swig.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
%define       V_new  1.3.24
%define       V_old  1.3.21

#   package information
Name:         swig
Summary:      Scripting Language Interface Compiler for C/C++
URL:          http://www.swig.org/
Vendor:       D.M. Beazley
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Development
License:      BSD-style
Version:      %{V_new}
Release:      20050306

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/sourceforge/swig/swig-%{V_new}.tar.gz
Source1:      http://osdn.dl.sourceforge.net/sourceforge/swig/swig-%{V_old}.tar.gz
Patch0:       swig.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, make, libtool
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    SWIG is an interface compiler that connects programs written in
    C, C++, and Objective-C with scripting languages including Perl,
    Python, and Tcl/Tk. It works by taking the declarations commonly
    found in C/C++ header files and using them to generate the glue code
    (wrappers) that scripting languages need to access the underlying
    C/C++ code.

%track
    prog swig = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/swig/
        regex     = swig-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -D -T -a 1
    %patch -p0

%build
    ( cd SWIG-%{V_old}
      CC="%{l_cc}" \
      CXX="%{l_cxx}" \
      CFLAGS="%{l_cflags -O}" \
      CXXFLAGS="%{l_cxxflags -O}" \
      ./configure \
          --prefix=%{l_prefix} \
          --with-swiglibdir=%{l_prefix}/libexec/swig/old \
          --disable-shared \
          --without-x
      mv libtool libtool.orig
      ln -s %{l_prefix}/bin/libtool .
      echo "**** EXPECT VARIOUS BUILD FAILURES INSIDE SWIG EXAMPLES! IT IS OK! ****"
      %{l_make} %{l_mflags}
      %{l_make} %{l_mflags} runtime
    ) || exit $?
    ( cd SWIG-%{V_new}
      CC="%{l_cc}" \
      CXX="%{l_cxx}" \
      CFLAGS="%{l_cflags -O}" \
      CXXFLAGS="%{l_cxxflags -O}" \
      ./configure \
          --prefix=%{l_prefix} \
          --with-swiglibdir=%{l_prefix}/libexec/swig \
          --disable-shared \
          --without-x
      echo "**** EXPECT VARIOUS BUILD FAILURES INSIDE SWIG EXAMPLES! IT IS OK! ****"
      %{l_make} %{l_mflags}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd SWIG-%{V_old}
      %{l_make} %{l_mflags} install install-runtime DESTDIR=$RPM_BUILD_ROOT
      mv $RPM_BUILD_ROOT%{l_prefix}/bin/swig \
         $RPM_BUILD_ROOT%{l_prefix}/bin/swig-old
    ) || exit $?
    ( cd SWIG-%{V_new}
      %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ) || exit $?
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

