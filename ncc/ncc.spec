##
##  ncc.spec -- OpenPKG RPM Specification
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
Name:         ncc
Summary:      C Code Program Analysis
URL:          http://students.ceid.upatras.gr/~sxanth/ncc/
Vendor:       Stelios Xanthakis
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Language
License:      GPL
Version:      1.9
Release:      20040910

#   list of sources
Source0:      http://students.ceid.upatras.gr/~sxanth/ncc/ncc-%{version}.tar.gz
Patch0:       ncc.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, gcc, ncurses, make
PreReq:       OpenPKG, openpkg >= 20040130, X11, gcc, ncurses
AutoReq:      no
AutoReqProv:  no

%description
    NCC provides program analysis data of C source code, i.e., program
    flow and usage of variables. It works in combination with GCC and
    provides a textual program flow browser.

%track
    prog ncc = {
        version   = %{version}
        url       = http://students.ceid.upatras.gr/~sxanth/ncc/
        regex     = ncc-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    rm -f ncc
    touch *
    %{l_shtool} subst \
        -e 's;/usr/include/nognu;%{l_prefix}/share/ncc/nognu;' \
        config.h

%build
    x11_incdir=`%{l_prefix}/etc/rc --query x11_incdir`
    x11_libdir=`%{l_prefix}/etc/rc --query x11_libdir`
    %{l_make} %{l_mflags} \
        CC="%{l_cxx} -I$x11_incdir -L$x11_libdir" \
        LCFLAGS="%{l_cxxflags -O}"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/share/ncc
    %{l_shtool} install -c -s -m 755 \
        objdir/ncc $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        nccnav/nccnav $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        doc/nognu $RPM_BUILD_ROOT%{l_prefix}/share/ncc/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

