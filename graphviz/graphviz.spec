##
##  graphviz.spec -- OpenPKG RPM Specification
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
Name:         graphviz
Summary:      Graph Visualization Tool
URL:          http://www.graphviz.org/
Vendor:       AT&T
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Graphics
License:      GPL
Version:      1.14
Release:      20040831

#   package options
%option       with_x11   yes

#   list of sources
Source0:      http://www.graphviz.org/pub/graphviz/ARCHIVE/graphviz-%{version}.tar.gz
Patch0:       graphviz.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, freetype, png, jpeg, gcc, make, flex, bison
PreReq:       OpenPKG, openpkg >= 20040130, freetype, png, jpeg
%if "%{with_x11}" == "yes"
BuildPreReq:  X11
PreReq:       X11
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Graphviz is a set of graph drawing tools. Graph drawing addresses
    the problem of visualizing structural information by constructing
    geometric representations of abstract graphs and networks.
    Automatic generation of graph drawings has important applications
    in key technologies such as database design, software engineering,
    VLSI and network design and visual interfaces in other domains.

%track
    prog graphviz = {
        version   = %{version}
        url       = http://www.graphviz.org/pub/graphviz/ARCHIVE/
        regex     = graphviz-(\d+\.\d+(\.\d+)*)\.tar.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-extraincludedir=%{l_prefix}/include \
        --with-extralibdir=%{l_prefix}/lib \
        --with-freetypeincludedir=%{l_prefix}/include \
        --with-freetypelibdir=%{l_prefix}/lib \
        --with-pngincludedir=%{l_prefix}/include \
        --with-pnglibdir=%{l_prefix}/lib \
        --with-jpegincludedir=%{l_prefix}/include \
        --with-jpeglibdir=%{l_prefix}/lib \
        --without-tclsh \
        --without-wish \
%if "%{with_x11}" == "yes"
        --with-x \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
%else
        --without-x \
%endif
        --disable-shared \
        --enable-static
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib
%if "%{with_x11}" != "yes"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/graphviz/lefty
%endif
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

