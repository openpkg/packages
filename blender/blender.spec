##
##  blender.spec -- OpenPKG RPM Specification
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

#   FIXME: rse: -pthread is not portable enough
#   FIXME: rse: fails to compile because -lSDL is not taken over -- needs Makefile hacking
#   FIXME: ms:  has possible dependency to libusb (?)

#   package version
%define       V_opkg 2.34.0
%define       V_dist 2.34

#   package information
Name:         blender
Summary:      Modeling/Rendering/Animation Engine
URL:          http://www.blender.org/
Vendor:       The Blender Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        JUNK
Group:        Graphics
License:      GPL
Version:      %{V_opkg}
Release:      20041117

#   list of sources
Source0:      http://download.blender.org/source/blender-%{V_dist}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, python, gcc
PreReq:       OpenPKG, openpkg >= 20040130, X11, python
BuildPreReq:  openssl, zlib, png, jpeg, freetype, sdl, mesa
PreReq:       openssl, zlib, png, jpeg, freetype, sdl, mesa
AutoReq:      no
AutoReqProv:  no

%description
    Blender is a production quality fully integrated 3D
    modeling/rendering/animation GUI and engine, originally developed
    for game graphics development.

%track
    prog blender = {
        comment   = "tho, 17.11.04: they scrapt cofigure in 2.35 using some other obscure config utility"
        version   = %{V_dist}
        url       = http://download.blender.org/source/
        regex     = blender-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q
    %{l_prefix}/bin/automake -a -c || true

%build
    CC="%{l_cc} -pthread" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags SDL python .} -I`%{l_rc} --query x11_incdir`" \
    LDFLAGS="%{l_ldflags python/config .} -L`%{l_rc} --query x11_libdir`" \
    LIBS="-lSDL -lm" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-ssl=%{l_prefix} \
        --with-freetype2=%{l_prefix} \
        --with-libjpeg=%{l_prefix} \
        --with-libpng=%{l_prefix} \
        --with-libz=%{l_prefix} \
        --with-sdl-prefix=%{l_prefix} \
        --disable-openal \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

