##
##  pearpc.spec -- OpenPKG RPM Specification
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
Name:         pearpc
Summary:      PowerPC Emulator
URL:          http://pearpc.sourceforge.net/
Vendor:       S. Biallas & S. Weyergraf
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Misc
License:      GPL
Version:      0.3.1
Release:      20040910

#   package options
%option       with_x11  yes

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/pearpc/pearpc-%{version}.tar.bz2
Patch0:       pearpc.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, nasm
PreReq:       OpenPKG, openpkg >= 20040130
%if "%{with_x11}" == "yes"
BuildPreReq:  X11, qt, libutf8
PreReq:       X11, qt, libutf8
%endif
AutoReq:      no
AutoReqProv:  no

%description
    PearPC is an architecture-independent PowerPC platform emulator
    capable of running most PowerPC operating systems, including
    Darwin/PPC, MacOS X and Mandrake-Linux/PPC.

%track
    prog pearpc = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/pearpc/
        regex     = pearpc-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q
    %patch -p0

%build
    #   configure program
%if "%{with_x11}" == "yes"
    gui=qt
%else
    gui=nogui
%endif
    cpu=generic
    case "%{l_platform -p}" in
        ix86-* ) cpu="jitc_x86" ;;
    esac
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags qt .}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="`/openpkg-dev/bin/pkg-config --libs qt-mt` -lutf8" \
    QTDIR="%{l_prefix}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-x \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
        --enable-gui=$gui \
        --enable-cpu=$cpu \
        --enable-release \
        --disable-debug

    #   build program
    %{l_make} %{l_mflags -O}

%install
    #   install program
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"

    #   install video driver
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/share/pearpc
    %{l_shtool} install -c -m 644 \
        video.x $RPM_BUILD_ROOT%{l_prefix}/share/pearpc/

    #   strip down installation
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    #   install default configuration
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/pearpc
    %{l_shtool} install -c -m 644 \
        -e 's;\(prom_driver_graphic = "\)\(video.x\);\1%{l_prefix}/share/pearpc/\2;' \
        -e 's;\(pci_ide0_master_image = "\).*$;\1%{l_prefix}/share/pearpc/darwin.img;' \
        -e 's;\(nvram_file = "\)\(nvram\);\1%{l_prefix}/share/pearpc/\2;' \
        ppccfg.example $RPM_BUILD_ROOT%{l_prefix}/etc/pearpc/ppc.cfg

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/pearpc/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

