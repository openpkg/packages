##
##  libart.spec -- OpenPKG RPM Package Specification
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

#   package versions
%define       V_major  2.3
%define       V_minor  19

#   package information
Name:         libart
Summary:      Library For High-Performance 2D Graphics
URL:          http://www.levien.com/libart/
Vendor:       Ralph Levien
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Graphics
License:      LGPL
Version:      %{V_major}.%{V_minor}
Release:      20070303

#   list of sources
Source0:      ftp://ftp.gnome.org/pub/gnome/sources/libart_lgpl/%{V_major}/libart_lgpl-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    Libart is a library for high-performance 2D graphics. It supports
    a very powerful imaging model, basically the same as SVG and the
    Java 2D API. It includes all PostScript imaging operations, and adds
    antialiasing and alpha-transparency. It is also highly tuned for
    incremental rendering. It contains data structures and algorithms
    suited to rapid, precise computation of Region of Interest, and a
    two-phase rendering pipeline optimized for interactive display.

%track
    prog libart = {
        version   = %{version}
        url       = ftp://ftp.gnome.org/pub/gnome/sources/libart_lgpl/%{V_major}/
        regex     = libart_lgpl-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q -n libart_lgpl-%{version}
    %{l_shtool} subst \
        -e 's;art_lgpl_2;art_lgpl;g' \
        -e 's;libart-2\.0\.pc;XXX;g' \
        -e 's;libart-2\.0;libart;g' \
        -e 's;XXX;libart-2.0.pc;g' \
        libart-2.0.pc.in \
        libart-config.in
    %{l_shtool} subst \
        -e 's;libart_lgpl_2;libart_lgpl;g' \
        -e 's;libart-2\.0\.pc;XXX;g' \
        -e 's;/libart-2\.0;/libart;g' \
        -e 's;XXX;libart-2.0.pc;g' \
        configure \
        Makefile.in
    %{l_shtool} subst \
        -e '/LINENO: error: C[+]* preprocessor/{N;N;N;N;s/.*/:/;}' \
        configure

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    GREP="grep" \
    ./configure \
        --prefix=%{l_prefix} \
        --enable-static \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/*.la
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

