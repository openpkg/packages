##
##  graphviz.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2002 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2002 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2002 Ralf S. Engelschall <rse@engelschall.com>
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
URL:          http://www.research.att.com/sw/tools/graphviz/
Vendor:       AT&T
Packager:     The OpenPKG Project
Distribution: OpenPKG [BRK]
Group:        Graphics
License:      GPL
Version:      1.8.3
Release:      20020402

#   list of sources
Source0:      http://www.research.att.com/sw/tools/graphviz/dist/graphviz-%{version}.tgz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, freetype, png, jpeg
PreReq:       OpenPKG, openpkg >= 20020206, freetype, png, jpeg
AutoReq:      no
AutoReqProv:  no

%description
     Graphviz is a set of graph drawing tools. Graph drawing addresses
     the problem of visualizing structural information by constructing
     geometric representations of abstract graphs and networks.
     Automatic generation of graph drawings has important applications
     in key technologies such as database design, software engineering,
     VLSI and network design and visual interfaces in other domains.
    
%prep
    %setup -q

%build
    PATH="%{l_prefix}/bin:$PATH"; export PATH
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-extraincludedir=%{l_prefix}/include \
        --with-extralibdir=%{l_prefix}/lib \
        --with-freetypeincludedir=%{l_prefix}/include/freetype2 \
        --with-freetypelibdir=%{l_prefix}/lib \
        --with-pngincludedir=%{l_prefix}/include \
        --with-pnglibdir=%{l_prefix}/lib \
        --with-jpegincludedir=%{l_prefix}/include \
        --with-jpeglibdir=%{l_prefix}/lib \
        --disable-shared \
        --enable-static
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/charset.alias
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

