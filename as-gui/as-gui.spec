##
##  as-gui.spec -- OpenPKG RPM Package Specification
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
Name:         as-gui
Summary:      Accounting System (AS) Graphical User Interface (GUI)
URL:          http://www.ossp.org/pkg/tool/as/
Vendor:       Michael Schloh von Bennewitz
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Finance
License:      GPL
Version:      0.7.7
Release:      20061015

#   package options
%option       with_mico    yes
%option       with_esoap   yes

#   list of sources
Source0:      ftp://ftp.ossp.org/pkg/tool/as/as-gui-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20050615, qt >= 3.2.3, pkgconfig, make
PreReq:       OpenPKG, openpkg >= 20050615, qt >= 3.2.3
%if "%{with_mico}" == "yes"
BuildPreReq:  mico
PreReq:       mico
%endif
%if "%{with_esoap}" == "yes"
BuildPreReq:  easysoap
PreReq:       easysoap
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Accounting System (AS) is a time tracking and accounting system. AS
    GUI is the graphical user interface client.

%track
    prog as-gui = {
        version   = %{version}
        url       = ftp://ftp.ossp.org/pkg/tool/as/
        regex     = as-gui-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n as-gui-%{version}
    cp %{l_shtool} .
    %{l_shtool} subst \
        -e 's;\($(IDL) --c++-suffix=cpp\) \($<\);\1 --use-quotes \2;' \
        Makefile.in

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CPPFLAGS="%{l_cppflags}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --datadir=%{l_prefix}/share/as-gui \
        --x-includes=`%{l_rc} --query x11_incdir` \
        --x-libraries=`%{l_rc} --query x11_libdir` \
%if "%{with_mico}" == "yes"
        --with-mico=%{l_prefix} \
%endif
%if "%{with_esoap}" == "yes"
        --with-esoap=%{l_prefix} \
%endif
        --with-qt=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

