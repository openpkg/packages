##
##  mozilla-mplayer.spec -- OpenPKG RPM Specification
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

#   FIXME: tho: segfaults during runtime

#   versions of individual parts
%define       V_gecko_sdk        1.7.2

#   package information
Name:         mozilla-mplayer
Summary:      Mozilla MPlayer Plugin
URL:          http://mplayerplug-in.sourceforge.net/
Vendor:       Kevin DeKorte
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Web
License:      GPL
Version:      2.66
Release:      20040829

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/mplayerplug-in/mplayerplug-in-%{version}.tar.gz
Source1:      ftp://ftp.mozilla.org/pub/mozilla.org/mozilla/releases/mozilla%{V_gecko_sdk}/gecko-sdk-i686-pc-linux-gnu-%{V_gecko_sdk}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, gcc
PreReq:       OpenPKG, openpkg >= 20040130, X11, mozilla, mplayer
AutoReq:      no
AutoReqProv:  no

%description
    This is the MPLayer Plugin for the Mozilla web browser. It allows
    embedded playing of Windows Media, Quicktime and MPEG video format
    files.

%track
    prog mozilla-mplayer = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/mplayerplug-in/
        regex     = mplayerplug-in-(__VER__)\.tar\.gz
    }
    prog mozilla-mplaer:gecko-sdk = {
        version   = %{V_gecko_sdk}
        url       = http://ftp.mozilla.org/pub/mozilla.org/mozilla/releases/
        regex     = mozilla\.\*/gecko-sdk-i686-pc-linux-gnu-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n mplayerplug-in
    %setup -q -n mplayerplug-in -a 1
    %{l_shtool} subst \
        -e '/\/etc\/mplayerplug/s;/etc;%{l_prefix}/etc/mozilla-mplayer;' \
        Source/plugin-setup.cpp

%build
    CC="%{l_cc}" \
    CPPFLAGS="%{l_cppflags} -I`%{l_prefix}/etc/rc --query x11_incdir`" \
    CFLAGS="%{l_cflags -O} %{l_cppflags} -I`%{l_prefix}/etc/rc --query x11_incdir`" \
    CPPFLAGS="%{l_cppflags} -I`%{l_prefix}/etc/rc --query x11_incdir`" \
    LIBS="%{l_ldflags} -L`%{l_prefix}/etc/rc --query x11_libdir`" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-x \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
        --disable-gtk2 \
        --enable-gtk1 \
        --with-gecko-sdk=./gecko-sdk
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/mozilla-mplayer \
        $RPM_BUILD_ROOT%{l_prefix}/lib/mozilla/plugins
    %{l_shtool} install -c -m 755 \
        mplayerplug-in.so $RPM_BUILD_ROOT%{l_prefix}/lib/mozilla/plugins/
    %{l_shtool} install -c -m 644 \
        mplayerplug-in.conf mplayerplug-in.types \
        $RPM_BUILD_ROOT%{l_prefix}/etc/mozilla-mplayer/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/mozilla-mplayer/*' \
        '%not %dir %{l_prefix}/lib/mozilla' \
        '%not %dir %{l_prefix}/lib/mozilla/plugins'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

