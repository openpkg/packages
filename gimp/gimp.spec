##
##  gimp.spec -- OpenPKG RPM Specification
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
Name:         gimp
Summary:      GNU Image Manipulation Program
URL:          http://www.gimp.org/
Vendor:       Peter Mattis, Spencer Kimball
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Graphics
License:      GPL
Version:      2.0.0
Release:      20040324

#   list of sources
Source0:      ftp://ftp.gimp.org/pub/gimp/v2.0/v%{version}/gimp-%{version}.tar.bz2

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, libiconv, gtk2, glib2, gcc
BuildPreReq:  tiff, jpeg, png, xpm, zlib, make, pkgconfig
PreReq:       OpenPKG, openpkg >= 20040130, libiconv, gtk2, glib2
PreReq:       tiff, jpeg, png, xpm, zlib
AutoReq:      no
AutoReqProv:  no

%description
    The GIMP is the GNU Image Manipulation Program. It is a freely
    distributed piece of software suitable for such tasks as photo
    retouching, image composition and image authoring.

%track
    prog gimp = {
        version   = %{version}
        url       = ftp://ftp.gimp.org/pub/gimp/
        regex     = (?<!\w)v(2\.[024])
        url       = ftp://ftp.gimp.org/pub/gimp/v__NEWVER__/
        regex     = (?<!\w)v(__VER__)
        url       = ftp://ftp.gimp.org/pub/gimp/v__NEWVER1__/v__NEWVER__/
        regex     = gimp-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q

%build
    CC="%{l_cc} %{l_cppflags tiff gtk2 glib2}" \
    CFLAGS="%{l_cflags -O} %{l_cppflags tiff gtk2 glib2}" \
    CPPFLAGS="%{l_cppflags tiff gtk2 glib2}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lpangoft2" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-shared \
        --enable-static \
        --with-x \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
        --with-gimpdir=.gimp \
        --with-html-dir=%{l_prefix}/share/gimp/doc \
        --disable-print
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/lib*.so*
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/aclocal
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/locale
    ( cd $RPM_BUILD_ROOT%{l_prefix}/bin
      rm -f gimp; mv gimp-[0-9].[0-9]* gimp
      rm -f gimptool; mv gimptool-[0-9].[0-9]* gimptool
      rm -f gimp-remote; mv gimp-remote-[0-9].[0-9]* gimp-remote
      rm -f gimp-config; ln gimptool gimp-config
    ) || exit $?
    ( cd $RPM_BUILD_ROOT%{l_prefix}/man/man1
      rm -f gimp.1; mv gimp-[0-9].[0-9]*.1 gimp.1
      rm -f gimptool.1; mv gimptool-[0-9].[0-9]*.1 gimptool.1
      rm -f gimp-remote.1; mv gimp-remote-[0-9].[0-9]*.1 gimp-remote.1
    ) || exit $?
    ( cd $RPM_BUILD_ROOT%{l_prefix}/man/man5
      rm -f gimprc.5; mv gimprc-[0-9].[0-9]*.5 gimprc.5
    ) || exit $?
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

