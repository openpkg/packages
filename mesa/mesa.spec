##
##  mesa.spec -- OpenPKG RPM Specification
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
Name:         mesa
Summary:      OpenGL Toolkit
URL:          http://www.mesa3d.org/
Vendor:       Brian Paul
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        XWindow
License:      LGPL
Version:      5.0.2
Release:      20040406

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/sourceforge/mesa3d/MesaLib-%{version}.tar.bz2
Source1:      http://osdn.dl.sourceforge.net/sourceforge/mesa3d/MesaDemos-%{version}.tar.bz2
Patch0:       mesa.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, gcc, make, autoconf
PreReq:       OpenPKG, openpkg >= 20040130, X11
AutoReq:      no
AutoReqProv:  no

%description
    Mesa is a 3-D graphics library with an API which is very similar to
    that of OpenGL. To the extent that Mesa utilizes the OpenGL command
    syntax or state machine, it is being used with authorization from
    Silicon Graphics, Inc. (SGI).

%track
    prog mesa:MesaDemos = {
        comment   = "rse: 6.0.1 is still not GCC 3.3 clean, so wait"
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/mesa3d/
        regex     = MesaDemos-(5\.[02468]\.[0-9]|6\.[02468]\.[2-9])\.tar\.bz2
    }
    prog mesa:MesaLib = {
        comment   = "rse: 6.0.1 is still not GCC 3.3 clean, so wait"
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/mesa3d/
        regex     = MesaLib-(5\.[02468]\.[0-9]|6\.[02468]\.[2-9])\.tar\.bz2
    }

%prep
    %setup -q -n Mesa-%{version}
    %setup -q -n Mesa-%{version} -T -D -b 1
    %patch -p0

%build
    %{l_prefix}/bin/autoconf
    %{l_shtool} subst \
        -e 's;-malign-;-falign-;g' \
        configure
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/mesa \
        --with-pic \
        --with-x \
        --disable-x86 \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
        --disable-shared \
        --enable-static
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

