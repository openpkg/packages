##
##  xmms.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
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
Name:         xmms
Summary:      X Mulitmedia System
URL:          http://www.xmms.org/
Vendor:       Peter Alm
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Audio
License:      GPL
Version:      1.2.7
Release:      20030629

#   list of sources
Source0:      http://xmms.org/files/1.2.x/xmms-%{version}.tar.bz2
Patch0:       xmms.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030114, X11
BuildPreReq:  gtk, glib, glib::with_threads = yes
BuildPreReq:  libxml, libmikmod, vorbis-libs
PreReq:       OpenPKG, openpkg >= 20030114, X11
PreReq:       gtk, glib, glib::with_threads = yes
PreReq:       libxml, libmikmod, vorbis-libs
AutoReq:      no
AutoReqProv:  no

%description
    The X Multimedia System (XMMS) is a cross-platform Multimedia player
    for Unix/X11 resembling the look & feel of the popular WinAmp.

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags}" \
    CPPFLAGS="%{l_cppflags} -I%{l_prefix}/include/libxml2/libxml" \
    LDFLAGS="%{l_ldflags}" \
    XML_CONFIG="%{l_prefix}/bin/xml2-config" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-x \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
        --enable-static \
        --with-glib-prefix=%{l_prefix} \
        --with-gtk-prefix=%{l_prefix} \
        --with-libxml-prefix=%{l_prefix} \
        --with-libmikmod-prefix=%{l_prefix} \
        --enable-vorbis \
        --with-vorbis-prefix=%{l_prefix} \
        --with-ogg-prefix=%{l_prefix} \
        --without-gnome \
        --disable-esd \
        --disable-nls \
        --disable-3dnow \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/wmxmms
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/xmms/*/lib*
    rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man1/gnomexmms.1
    rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man1/wmxmms.1
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

