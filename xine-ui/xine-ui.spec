##
##  xine-ui.spec -- OpenPKG RPM Specification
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
Name:         xine-ui
Summary:      Media Player User Interface
URL:          http://www.xinehq.de/
Vendor:       Guenter Bartsch et al.
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Video
License:      GPL
Version:      0.99.1
Release:      20040420

#   list of sources
Source0:      http://download.sourceforge.net/xine/xine-ui-%{version}.tar.gz
Patch0:       xine-ui.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, gcc, sed
PreReq:       OpenPKG, openpkg >= 20040130, X11
BuildPreReq:  xine-lib, libiconv, gettext, readline, ncurses, curl, png
PreReq:       xine-lib, libiconv, gettext, readline, ncurses, curl, png
AutoReq:      no
AutoReqProv:  no

%description
    This is the xine user interface, implementing a multimedia viewer.
    It plays back CDs, DVDs, and VCDs. It also decodes multimedia files
    like AVI, MOV, WMV, and MP3 from local disk drives, and displays
    multimedia streamed over the Internet. It interprets many of the
    most common multimedia formats available and some of the most
    uncommon formats, too.

%track
    prog xine-ui = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/xine/
        regex     = xine-ui-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e 's;[ \t]*/usr/local/lib${libsuff};;g' \
        -e 's;[ \t]*-I/usr/local/include;;g' \
        -e 's;[ \t]*/usr/local/include;;g' \
        -e 's;[ \t]*-L/usr/local/lib;;g' \
        -e 's;[ \t]*/usr/local/lib;;g' \
        configure

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags ncurses}"
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lintl -liconv" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-x \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
        --enable-static --disable-shared \
        --with-libiconv-prefix=%{l_prefix} \
        --with-xine-prefix=%{l_prefix} \
        --with-curses \
        --disable-mbs \
        --with-readline=%{l_prefix} \
        --with-curl-prefix=%{l_prefix} \
        --with-png-prefix=%{l_prefix}
    %{l_make} %{l_mflags -O} CPPFLAGS="%{l_cppflags ncurses}"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/share/xine/desktop \
        $RPM_BUILD_ROOT%{l_prefix}/share/xine/visuals \
        $RPM_BUILD_ROOT%{l_prefix}/share/xine/skins/xinetic \
        $RPM_BUILD_ROOT%{l_prefix}/share/xine/skins/cloudy \
        $RPM_BUILD_ROOT%{l_prefix}/share/xine/skins/CelomaChrome \
        $RPM_BUILD_ROOT%{l_prefix}/share/pixmaps
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -rf \
        $RPM_BUILD_ROOT%{l_prefix}/man/de/ \
        $RPM_BUILD_ROOT%{l_prefix}/man/es/ \
        $RPM_BUILD_ROOT%{l_prefix}/man/fr/ \
        $RPM_BUILD_ROOT%{l_prefix}/man/pl/ \
        $RPM_BUILD_ROOT%{l_prefix}/share/doc/ \
        $RPM_BUILD_ROOT%{l_prefix}/share/locale/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

