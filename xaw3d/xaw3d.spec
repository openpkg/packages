##
##  xaw3d.spec -- OpenPKG RPM Specification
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
Name:         xaw3d
Summary:      X-Window Athena Widgets 3D
URL:          ftp://ftp.x.org/contrib/widgets/Xaw3d/R6.3/
Vendor:       Unknown
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        XWindow
License:      GPL
Version:      1.5
Release:      20040207

#   list of sources
Source0:      ftp://ftp.x.org/contrib/widgets/Xaw3d/R6.3/Xaw3d-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, binutils, bison, flex, gcc
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    xaw3d is a set of 3D widgets based on the R6.1 Athena Widget set, which
    adds a three dimensional appearance on some of the widgets of X11
    applications linked against libXaw3d instead of libXaw.

%track
    prog xaw3d = {
        version   = %{version}
        url       = ftp://ftp.x.org/contrib/widgets/Xaw3d/R6.3/
        regex     = Xaw3d-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %{l_shtool} subst \
        -e 's;^\(#ifdef HAS_WCTYPE_H\)$;\1_DO_NOT_USE;' \
        xc/lib/Xaw3d/XawI18n.h
    %{l_shtool} subst \
        -e 's;NormalLibXaw;YES;' \
        -e 's;SharedLibXaw;NO;' \
        xc/lib/Xaw3d/Imakefile

%build
    cd xc/lib/Xaw3d/
    %{l_shtool} mkdir -f -p -m 755 X11/Xaw3d
    ( cd X11/Xaw3d; ln -s ../../*.h . ) || exit $?
    PATH=$PATH:`%{l_prefix}/etc/rc --query x11_bindir`
    #   xmkmf -a
    x11config=`%{l_prefix}/etc/rc --query x11_libdir`/X11/config
    imake -DHasGcc2 -UHasSunC -DUseInstalled -I$x11config
    %{l_make} Makefiles IMAKE_DEFINES="-DHasGcc2 -UHasSunC"
    %{l_make} includes
    %{l_make} CC="%{l_cc}" \
        EXTRA_DEFINES="-DARROW_SCROLLBAR -DUSEGRAY" EXTRA_INCLUDES="-I."

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/include/X11/Xaw3d \
        $RPM_BUILD_ROOT%{l_prefix}/lib
    %{l_shtool} install -c -m 644 \
        xc/lib/Xaw3d/*.h $RPM_BUILD_ROOT%{l_prefix}/include/X11/Xaw3d/
    %{l_shtool} install -c -m 644 \
        xc/lib/Xaw3d/libXaw3d.a $RPM_BUILD_ROOT%{l_prefix}/lib/
    ln -s Xaw3d $RPM_BUILD_ROOT%{l_prefix}/include/X11/Xaw
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

