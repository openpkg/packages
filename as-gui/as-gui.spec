##
##  as-gui.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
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
URL:          http://as.is.eu.cw.com/
Vendor:       Michael Schloh von Bennewitz
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Editor
License:      GPL
Version:      0.7.4
Release:      20030905

#   package options
%option       with_mico    yes
%option       with_esoap   yes

#   list of sources
Source0:      http://as.is.eu.cw.com/source/as-gui-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, qt >= 3.2-20030806, pkgconfig, gcc, make
PreReq:       OpenPKG, openpkg >= 20020206, qt >= 3.2-20030806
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
    Accounting System (AS) is the Cable & Wireless time tracking and
    accounting system. AS GUI is the graphical user interface client.

%prep
    %setup -q -n as-gui-%{version}

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CPPFLAGS="%{l_cppflags}" \
    CFLAGS="%{l_cflags -O} `%{l_prefix}/bin/pkg-config --cflags qt`" \
    CXXFLAGS="%{l_cxxflags -O} `%{l_prefix}/bin/pkg-config --cflags qt`" \
    LDFLAGS="%{l_ldflags} `%{l_prefix}/bin/pkg-config --libs-only-L qt`" \
    LIBS="`%{l_prefix}/bin/pkg-config --libs-only-l qt`"
    ./configure \
        --prefix=%{l_prefix} \
        --datadir=%{l_prefix}/share/as-gui \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
%if "%{with_mico}" == "yes"
        --with-mico=%{l_prefix} \
%endif
%if "%{with_esoap}" == "yes"
        --with-esoap=%{l_prefix} \
%endif
        --with-qtdir=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

