##
##  xboard.spec -- OpenPKG RPM Specification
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
Name:         xboard
Summary:      Chess Graphical User Interface
URL:          http://www.tim-mann.org/xboard.html
Vendor:       Tim Mann
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Games
License:      GPL
Version:      4.2.7
Release:      20040207

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/xboard/xboard-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11
PreReq:       OpenPKG, openpkg >= 20040130, X11
BuildPreReq:  xaw3d
PreReq:       xaw3d
AutoReq:      no
AutoReqProv:  no

%description
    The xboard graphical user interfaces for chess displays a
    chessboard on the screen, accepts moves made with the mouse,
    and loads and saves games in Portable Game Notation (PGN).
    It serves as a front end for many different chess services
    including chess engines and chess servers. This version is
    patched to start GNU chess 5.XX (gnuchess not gnuchessx)
    when launched with no server options.

%track
    prog xboard = {
        version   = %{version}
        url       = ftp://ftp.gnu.org/gnu/xboard/
        regex     = xboard-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e 's;gnuchessx;gnuchess xboard;1' \
        xboard.h
    %{l_shtool} subst \
        -e 's;\(infodir\ =\ \$(prefix)\/\)share\/\(info\);\1\2;1' \
        Makefile.in

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --infodir=%{l_prefix}/info/ \
        --sysconfdir=%{l_prefix}/etc/xboard \
        --localstatedir=%{l_prefix}/var/xboard \
        --oldincludedir=%{l_prefix}/include/ \
        --with-x \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
        --with-Xaw3d \
        --enable-xpm \
        --disable-sigint
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/info \
        $RPM_BUILD_ROOT%{l_prefix}/man/man6 \
        $RPM_BUILD_ROOT%{l_prefix}/var/xboard
    %{l_shtool} install -c -s -m 755 \
        xboard zic2xpm $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        xboard.info $RPM_BUILD_ROOT%{l_prefix}/info/
    %{l_shtool} install -c -m 644 \
        xboard.man $RPM_BUILD_ROOT%{l_prefix}/man/man6/xboard.6
    %{l_shtool} install -c -m 644 \
        zic2xpm.man $RPM_BUILD_ROOT%{l_prefix}/man/man6/zic2xpm.6
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

