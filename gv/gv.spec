##
##  gv.spec -- OpenPKG RPM Specification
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
Name:         gv
Summary:      User Interface for Ghostscript
URL:          http://wwwthep.physik.uni-mainz.de/~plass/gv/
Vendor:       Johannes Plass
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        XWindow
License:      GPL
Version:      3.5.8
Release:      20040702

#   list of sources
Source0:      ftp://ftpthep.physik.uni-mainz.de/pub/gv/unix/gv-%{version}.tar.gz
Source1:      gv.sh
Patch0:       gv.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, xaw3d, ghostscript, gcc
PreReq:       OpenPKG, openpkg >= 20040130, X11, xaw3d, ghostscript
AutoReq:      no
AutoReqProv:  no

%description
    The gv program allows for PostScript and PDF document viewing and
    nagivating on an X display. It essentially provides a user
    interface for the ghostscript interpreter in which gv depends.
    Please note that gv is derived from Tim Theisen's ghostview
    version 1.5.

%track
    prog gv = {
        version   = %{version}
        url       = ftp://ftpthep.physik.uni-mainz.de/pub/gv/unix/
        regex     = gv-(\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p1

%build
    #   workaround problems with macros on #include commands
    %{l_shtool} subst \
        -e 's;\(include[ 	]*\)INC_X11(\([^)]*\));\1<X11/\2>;g' \
        -e 's;\(include[ 	]*\)INC_XMU(\([^)]*\));\1<X11/Xmu/\2>;g' \
        -e 's;\(include[ 	]*\)INC_XAW(\([^)]*\));\1<X11/Xaw3d/\2>;g' \
        `find . -name "*.[ch]" -print`

    #   workaround trouble with manpage building
    cp doc/gv.man source/gv.man

    #   make sure OpenPKG Xaw3d is found
    %{l_shtool} subst \
        -e 's;^\(DEFINES[ 	]*=\)\(.*\);\1 %{l_cppflags} \2;' \
        -e 's;^\(SYS_LIBS_1[ 	]*=\)\(.*\);\1 %{l_ldflags} \2;' \
        source/Imakefile

    #   generate Makefiles and build gv
    PATH=$PATH:`%{l_prefix}/etc/rc --query x11_bindir`
    #   xmkmf -a
    x11config=`%{l_prefix}/etc/rc --query x11_libdir`/X11/config
    imake -DHasGcc2 -UHasSunC -DUseInstalled -I$x11config
    %{l_make} Makefiles IMAKE_DEFINES="-DHasGcc2 -UHasSunC"
    %{l_make} includes
    %{l_make} CC="%{l_cc}" RMAN="true"

%install
    rm -rf $RPM_BUILD_ROOT

    #   create hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/gv \
        $RPM_BUILD_ROOT%{l_prefix}/share/gv

    #   install gv
    %{l_shtool} install -c -s -m 755 \
        source/gv $RPM_BUILD_ROOT%{l_prefix}/libexec/gv/

    #   install manpages
    %{l_shtool} install -c -m 644 \
        doc/gv.man $RPM_BUILD_ROOT%{l_prefix}/man/man1/gv.1

    #   install application resource
    %{l_shtool} install -c -m 644 \
        -e 's;\(:[ 	]*\)\(gs\);\1%{l_prefix}/bin/\2;' \
        source/GV.ad $RPM_BUILD_ROOT%{l_prefix}/share/gv/GV.ad

    #   install executable wrapper
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE gv.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/gv

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

