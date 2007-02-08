##
##  t1lib.spec -- OpenPKG RPM Package Specification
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
Name:         t1lib
Summary:      Postscript Type-1 Font Library
URL:          http://www.ibiblio.org/pub/Linux/libs/graphics/
Vendor:       Rainer Menzner
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Graphics
License:      LGPL
Version:      5.1.1
Release:      20070208

#   package options
%option       with_x11  no

#   list of sources
Source0:      http://www.ibiblio.org/pub/Linux/libs/graphics/t1lib-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, make, config
PreReq:       OpenPKG, openpkg >= 20040130
%if "%{with_x11}" == "yes"
BuildPreReq:  X11
PreReq:       X11
%endif
AutoReq:      no
AutoReqProv:  no

%description
    t1lib is a rasterizer library for Adobe Type 1 Fonts. It supports
    rotation and transformation, kerning underlining and antialiasing.
    It does not need X11, but special functions for X11 are provided.
    AFM-files can be generated from Type 1 font files and font
    subsetting is also easily possible. It also includes Composite
    Character support.

%track
    prog t1lib = {
        version   = %{version}
        url       = http://www.ibiblio.org/pub/Linux/libs/graphics/
        regex     = t1lib-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %{l_prefix}/bin/config install ac-tools

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --datadir=%{l_prefix}/etc \
%if "%{with_x11}" == "yes"
        --with-x \
        --x-includes=`%{l_rc} --query x11_incdir` \
        --x-libraries=`%{l_rc} --query x11_libdir` \
%else
        --without-x \
%endif
        --disable-shared
    %{l_make} %{l_mflags -O} without_doc

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} subst \
        -e "s;%{l_prefix}/etc/t1lib;$RPM_BUILD_ROOT%{l_prefix}/etc/t1lib;g" \
        lib/Makefile doc/Makefile
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix} \
        datadir=$RPM_BUILD_ROOT%{l_prefix}/etc
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/share/t1lib
    mv  $RPM_BUILD_ROOT%{l_prefix}/etc/t1lib/doc/t1lib_doc.pdf \
        $RPM_BUILD_ROOT%{l_prefix}/share/t1lib/t1lib.pdf
    rmdir $RPM_BUILD_ROOT%{l_prefix}/etc/t1lib/doc
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/t1lib/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

