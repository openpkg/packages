##
##  gv.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
URL:          http://www.gnu.org/software/gv/
Vendor:       Johannes Plass
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        XWindow
License:      GPL
Version:      3.6.1
Release:      20050223

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/gv/gv-%{version}.tar.gz
Source1:      gv.sh
Patch0:       gv.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, xaw3d, ghostscript, getopt, gcc, make
PreReq:       OpenPKG, openpkg >= 20040130, X11, xaw3d, ghostscript, getopt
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
        url       = ftp://ftp.gnu.org/gnu/gv/
        regex     = gv-(\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    needsetenv=no;
    case "%{l_platform -t}" in
        *-sunos5.[6-9] )
            %{l_shtool} subst \
                -e 's;@USE_SETENV_CODE_TRUE@;;g' \
                -e 's;@USE_SETENV_CODE_FALSE@;#;g' \
                Makefile.in \
                src/Makefile.in \
                doc/Makefile.in
        ;;
    esac

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags} -I`%{l_rc} --query x11_incdir`" \
    LDFLAGS="%{l_ldflags} -L`%{l_rc} --query x11_libdir`" \
    ./configure \
        --prefix=%{l_prefix} \
        --bindir=%{l_prefix}/libexec/gv \
        --with-x \
        --x-includes=`%{l_rc} --query x11_incdir` \
        --x-libraries=`%{l_rc} --query x11_libdir`
    %{l_make} %{l_mflags -O} LDADD="-lgetopt"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE gv.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/gv
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

