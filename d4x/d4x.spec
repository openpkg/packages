##
##  d4x.spec -- OpenPKG RPM Specification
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
Name:         d4x
Summary:      FTP/HTTP download manager for the X window system
URL:          http://www.krasu.ru/soft/chuchelo/
Vendor:       Maxim Koshelev
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Web
License:      Artistic
Version:      2.5.0final
Release:      20041111

#   list of sources
Source0:      http://www.krasu.ru/soft/chuchelo/files/d4x-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gtk2, libiconv
PreReq:       OpenPKG, openpkg >= 20040130, gtk2, libiconv
AutoReq:      no
AutoReqProv:  no

%description
    An all purpose file downloading facility, d4x uses either FTP
    oder HTTP protocols with support for proxiy servers and traffic
    limitation. It is multithreaded by design allowing for smooth
    multiple simulataneous downloads, and provides an X11 user interface
    for those not wishing to work with its command line interface.

    Its feature rich set of functionality include a mass downloading
    function, FTP search, built in scheduler, automatic download resume,
    wildcard support for FTP recursion, and filter support for HTTP
    recursion.

%track
    prog d4x = {
        version   = %{version}
        url       = http://www.krasu.ru/soft/chuchelo/files/
        regex     = d4x-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e 's;^\(LIBS=.*\)\$GLIB_LIBS \(\$GTK_LIBS\) \(\$LIBRX \$AO_LIBS"\);\1\2 $GLIB_LIBS \3;' \
        configure

%build
    ( echo "ac_cv_path_PKG_CONFIG=%{l_prefix}/bin/pkg-config"
    ) >config.cache
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags gtk2}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-x \
        --disable-nls \
        --enable-release \
        --cache-file=./config.cache \
        --with-libiconv-prefix=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/d4x/FAQ*
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/d4x/README*
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/d4x/LICENSE
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/d4x/TROUBLES
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

