##
##  mesa.spec -- OpenPKG RPM Specification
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
Version:      6.2.1
Release:      20050323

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
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/mesa3d/
        regex     = MesaDemos-(6\.[02468]\.\d+)\.tar\.bz2
    }
    prog mesa:MesaLib = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/mesa3d/
        regex     = MesaLib-(6\.[02468]\.\d+)\.tar\.bz2
    }

%prep
    %setup -q -n Mesa-%{version}
    %setup -q -n Mesa-%{version} -T -D -b 1
    %patch -p0

%build
    plat=""
    case "%{l_platform -t}" in
        *-freebsd* )
            plat="freebsd"
            ;;
        *-linux* )
            plat="linux"
            ;;
        i?86*-sunos* )
            plat="solaris-x86-gcc"
            ;;
        sun*-sunos* )
            plat="sunos5-gcc"
            ;;
    esac
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    X11LIB_DIR="`%{l_rc} --query x11_libdir`" \
    %{l_make} %{l_mflags} $plat

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/mesa \
        $RPM_BUILD_ROOT%{l_prefix}/include/GL
    %{l_shtool} install -s -c -m 755 \
        `find progs/demos/ -type f -prune -perm 755 -print` \
        `find progs/redbook/ -type f -prune -perm 755 -print` \
        `find progs/samples/ -type f -prune -perm 755 -print` \
        `find progs/xdemos/ -type f -prune -perm 755 -print` \
        $RPM_BUILD_ROOT%{l_prefix}/lib/mesa/
    %{l_shtool} install -c -m 644 \
        lib/* $RPM_BUILD_ROOT%{l_prefix}/lib/
    %{l_shtool} install -c -m 644 \
        include/GL/*.h $RPM_BUILD_ROOT%{l_prefix}/include/GL/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

