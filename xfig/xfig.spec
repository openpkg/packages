##
##  xfig.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2006 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2006 Ralf S. Engelschall <http://engelschall.com/>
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

#   package version
%define       V_major   3.2.5
%define       V_minor   5

#   package information
Name:         xfig
Summary:      Interactive Drawing Tool
URL:          http://xfig.org/
Vendor:       Brian V. Smith et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        DTP
License:      MIT-style
Version:      %{V_major}a%{V_minor}
Release:      20061013

#   list of sources
Source0:      http://xfig.org/software/xfig/%{V_major}-alpha/xfig.%{V_major}-alpha%{V_minor}.code_only.tar.gz
Source1:      xfig.sh
Patch0:       xfig.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130, X11, transfig
BuildPreReq:  zlib, jpeg, png, xpm, xaw3d
PreReq:       zlib, jpeg, png, xpm, xaw3d
AutoReq:      no
AutoReqProv:  no

%description
    xfig is an X Window System tool for creating basic vector graphics,
    including bezier curves, lines, rulers and more. The resulting
    graphics can be saved, printed on PostScript printers or converted
    to a variety of other formats (e.g., X11 bitmaps, Encapsulated
    PostScript, LaTeX).

%track
    prog xfig = {
        version   = %{V_major}_alpha%{V_minor}
        url       = http://www.xfig.org/art4.html
        regex     = xfig\.(__VER__[_-]alpha\d+)\.code_only\.tar\.gz
    }

%prep
    %setup -q -n xfig.%{V_major}-alpha%{V_minor}
    %patch -p0

%build
    #   configure package
    X11BINDIR=`%{l_rc} --query x11_bindir`
    %{l_shtool} subst \
        -e 's;^XCOMM \(BINDIR =\).*$;\1 %{l_prefix}/libexec/xfig;' \
        -e "s;^XCOMM \\(MKDIRHIER =\\).*\$;\\1 $X11BINDIR/mkdirhier;" \
        -e 's;^XCOMM \(XAPPLOADDIR =\) .*$;\1 %{l_prefix}/etc/X11/app-defaults;' \
        -e 's;^\(XFIGLIBDIR =\) .*$;\1 %{l_prefix}/lib/X11/xfig;' \
        -e 's;^\(PNGLIBDIR =\) .*$;\1 %{l_prefix}/lib;' \
        -e 's;^\(PNGINC =\) .*$;\1 %{l_cppflags libpng .};' \
        -e 's;^\(JPEGLIBDIR =\) .*$;\1 %{l_prefix}/lib;' \
        -e 's;^\(JPEGINC =\) .*$;\1 %{l_cppflags};' \
        -e 's;^XCOMM \(#define USEXPM\)$;\1;' \
        -e 's;^XCOMM \(#define USEXPM_ICON\)$;\1;' \
        -e 's;^\(XPMLIBDIR =\) .*$;\1 %{l_prefix}/lib;' \
        -e 's;^\(XPMINC =\) .*$;\1 %{l_cppflags X11 .};' \
        -e 's;^XCOMM \(#define XAW3D\)$;\1;' \
        -e 's;^\(XAW3DINC =\) .*$;\1 %{l_cppflags X11/Xaw3d .};' \
        -e 's;^\(#define I18N\)$;XCOMM \1;' \
        -e 's;^XCOMM \(USEINLINE = .*\)$;\1;' \
        Imakefile
    echo "DESTDIR = \"$RPM_BUILD_ROOT\"" >>Imakefile
    PATH="$PATH:`%{l_rc} --query x11_bindir`"
    x11config=`%{l_rc} --query x11_libdir`/X11/config
    imake -DHasGcc2 -UHasSunC -DUseInstalled -I$x11config
    %{l_make} Makefiles IMAKE_DEFINES="-DHasGcc2 -UHasSunC"
    %{l_make} includes
    %{l_make} xfig CC="%{l_cc}"

%install
    rm -rf $RPM_BUILD_ROOT

    #   install binaries
    %{l_make} install INSTALL='%{l_shtool} install'

    #   install shell wrapper script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE xfig.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/xfig

    #   strip binaries
    strip $RPM_BUILD_ROOT%{l_prefix}/libexec/xfig/* >/dev/null 2>&1 || true

    #   rearrange X11 application defaults
    ( cd $RPM_BUILD_ROOT%{l_prefix}/etc/X11/app-defaults
      %{l_shtool} install -c -m 644 \
          Fig Fig-classic
      %{l_shtool} install -c -m 644 \
          -e 's;^\(#include \)"Fig"$;\1"Fig-classic";' \
          Fig-color Fig
      rm -f Fig-color
    ) || exit $?

    #   generate file list
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} \
        '%not %dir %{l_prefix}/etc/X11' \
        '%not %dir %{l_prefix}/etc/X11/app-defaults' \
        '%not %dir %{l_prefix}/lib/X11' \
        '%config   %{l_prefix}/etc/X11/app-defaults/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

