##
##  gd.spec -- OpenPKG RPM Specification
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
Name:         gd
Summary:      Fast Graphics Generation Library
URL:          http://www.boutell.com/gd/
Vendor:       Thomas Boutell
Packager:     The OpenPKG Project
Distribution: OpenPKG [BASE]
Group:        Graphics
License:      GPL
Version:      2.0.9
Release:      20021211

#   list of sources
Source0:      http://www.boutell.com/gd/http/gd-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, png, zlib, jpeg, freetype
PreReq:       OpenPKG, openpkg >= 20020206, png, zlib, jpeg, freetype
Conflicts:    gd < 2, gd >= 3, gd1
AutoReq:      no
AutoReqProv:  no
Provides:     GD

%description
    GD is a graphics library. It allows your code to quickly draw images
    complete with lines, arcs, text, multiple colors, cut and paste
    from other images, and flood fills, and write out the result as a
    PNG or JPEG file. This is particularly useful in World Wide Web
    applications, where PNG and JPEG are two of the formats accepted for
    inline images by most browsers.

    Options: none

%prep
    %setup -q

%build
    ( echo "ac_cv_header_iconv_h=no" 
      echo "am_cv_func_iconv=no"
    ) >config.cache
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags} -I. -I%{l_prefix}/include/libpng -I%{l_prefix}/include/freetype2" \
    LDFLAGS="%{l_ldflags} -L." \
    LIBS="-lm" \
    ./configure \
        --cache-file=./config.cache \
        --prefix=%{l_prefix} \
        --with-x \
        --with-png=%{l_prefix} \
        --with-freetype=%{l_prefix} \
        --with-jpeg=%{l_prefix} \
        --disable-shared
    %{l_shtool} subst -e 's;-LNONE;;' Makefile
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* 2> /dev/null || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

