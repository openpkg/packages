##
##  ghostscript.spec -- OpenPKG RPM Specification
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
Name:         mgv
Summary:      Motif based PostScript viewer
URL:          http://www.trends.net/~mu
Vendor:       Eric A. Howe, Matthew D. Francey
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Graphics
License:      GNU
Version:      3.1.5
Release:      20030221

#   package options

#   list of sources
Source0:      http://www.trends.net/~mu/mgv-%{version}.tar.gz
Patch0:       mgv.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030211, X11, lesstif
PreReq:       OpenPKG, openpkg >= 20030211, lesstif
AutoReq:      no
AutoReqProv:  no

%description
    Mgv is a Motif based PostScript viewer.  Mgv started out as a Motif
    rewrite of the venerable Ghostview 1.5.

%prep
    %setup0 -q 
    %patch -p0

%build
    x11_inc=`%{l_prefix}/etc/rc --query x11_incdir`
    x11_lib=`%{l_prefix}/etc/rc --query x11_libdir`
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O} -I${x11_inc}" \
    LDFLAGS="%{l_ldflags} -L${x11_lib} -rpath ${x11_lib}" \
    ./configure \
        --prefix=%{l_prefix} \
        --datadir=%{l_prefix}/share/mgv
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT

    #   create filesystem hierachy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1

    #   install files
    %{l_shtool} install -c -s -m 755 \
        mgv $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -m 644 \
        mgv.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

