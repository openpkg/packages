##
##  xpm.spec -- OpenPKG RPM Specification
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
Name:         xpm
Summary:      XPM Image Format
URL:          http://koala.ilog.fr/lehors/xpm.html
Vendor:       Arnaud Le Hors
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Graphics
License:      X11
Version:      3.4k
Release:      20040207

#   list of sources
Source0:      http://koala.ilog.fr/ftp/pub/xpm/xpm-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, gcc
PreReq:       OpenPKG, openpkg >= 20040130, X11
AutoReq:      no
AutoReqProv:  no

%description
    XPM (X PixMap) is a format for storing/retrieving X pixmaps
    to/from files. Here is provided a library containing a set of
    four functions, similar to the X bitmap functions as defined
    in the Xlib: XpmCreatePixmapFromData, XpmCreateDataFromPixmap,
    XpmReadFileToPixmap and XpmWriteFileFromPixmap for respectively
    including, storing, reading and writing this format, plus
    four other: XpmCreateImageFromData, XpmCreateDataFromImage,
    XpmReadFileToImage and XpmWriteFileFromImage for working with images
    instead of pixmaps.

%track
    prog xpm = {
        version   = %{version}
        url       = http://koala.ilog.fr/ftp/pub/xpm/
        regex     = xpm-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    #   configure package
    %{l_shtool} subst \
        -e 's;^XCOMM \(IMAKE_DEFINES = -DSharedLibXpm=NO\);\1;' \
        Imakefile
    %{l_shtool} subst \
        -e 's;^XCOMM \(#define SharedLibXpm NO\);\1;' \
        lib/Imakefile
    PATH="$PATH:`%{l_prefix}/etc/rc --query x11_bindir`"

    #   xmkmf -a
    x11config=`%{l_prefix}/etc/rc --query x11_libdir`/X11/config
    imake -DHasGcc2 -UHasSunC -DUseInstalled -I$x11config
    %{l_make} Makefiles IMAKE_DEFINES="-DHasGcc2 -UHasSunC"
    %{l_make} includes

    #   build package
    %{l_make} %{l_mflags} MAKE=%{l_make}

%install
    rm -rf $RPM_BUILD_ROOT

    #   install package (manually because Imake stuff is nasty)
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib \
        $RPM_BUILD_ROOT%{l_prefix}/include/X11
    %{l_shtool} install -c -s -m 755 \
        cxpm/cxpm sxpm/sxpm $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        lib/libXpm.a $RPM_BUILD_ROOT%{l_prefix}/lib/
    %{l_shtool} install -c -m 644 \
        lib/xpm.h $RPM_BUILD_ROOT%{l_prefix}/include/X11/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

