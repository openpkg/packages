##
##  xmame.spec -- OpenPKG RPM Specification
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

#   FIXME: reasonable xmamerc not installed, hsdat7.zip not installed

#   package information
Name:         xmame
Summary:      Multi Arcade Machine Emulator (MAME)
URL:          http://www.mame.net/
Vendor:       Nicola Salmoria
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Games
License:      GPL
Version:      0.71.1
Release:      20030720

#   list of sources
Source0:      http://x.mame.net/download/xmame-%{version}.tar.bz2
Source1:      http://www.mame.net/zips/hsdat7.zip

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030708, X11, gcc, make
PreReq:       OpenPKG, openpkg >= 20030708, X11
BuildPreReq:  zlib
PreReq:       zlib
AutoReq:      no
AutoReqProv:  no

%description
    X-MAME is a port of the popular Multi Arcade Machine Emulator (MAME)
    to the X Window System. It is able to run over 1600 original arcade
    games through their ROM sets.

%prep
    %setup -q

%build
    os=""
    cpu=""
    case "%{l_target}" in
        *-freebsd* ) os="freebsd"; cpu="i386" ;;
        *-linux*   ) os="linux";   cpu="i386" ;;
        *-solaris* ) os="solaris"; cpu="risc" ;;
    esac
    x11_inc=`%{l_prefix}/etc/rc --query x11_incdir`
    x11_lib=`%{l_prefix}/etc/rc --query x11_libdir`
    %{l_make} %{l_mflags} \
        -f makefile.unix \
        CC="%{l_cc}" \
        CFLAGS="%{l_cppflags} -I$x11_inc -pipe -O2 -funroll-loops -fstrength-reduce -fomit-frame-pointer -ffast-math" \
        LDFLAGS="%{l_ldflags} -L$x11_lib" \
        PREFIX="%{l_prefix}" \
        XMAMEROOT="%{l_prefix}/etc/xmame" \
        ARCH="$os" \
        MY_CPU="$cpu" \
        X11INC="-I$x11_inc" \
        X11LIB="-L$x11_lib" \
        LIBS="%{l_ldflags}" \
        INCLUDE="%{l_cppflags}"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man6 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/xmame
    %{l_shtool} install -c -s -m 755 \
        xmame.x11 $RPM_BUILD_ROOT%{l_prefix}/bin/xmame
    %{l_shtool} install -c -m 644 \
        doc/xmame.6 $RPM_BUILD_ROOT%{l_prefix}/man/man6/xmame.6
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

