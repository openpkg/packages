##
##  gmime.spec -- OpenPKG RPM Specification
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

#   package version
%define       V_major 2.1
%define       V_minor 10

#   package information
Name:         gmime
Summary:      MIME Toolkit
URL:          http://spruce.sourceforge.net/gmime/
Vendor:       Jeffrey Stedfast
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Converter
License:      GPL
Version:      %{V_major}.%{V_minor}
Release:      20050112

#   list of sources
Source0:      http://spruce.sourceforge.net/gmime/sources/v%{V_major}/gmime-%{version}.tar.gz
Patch0:       gmime.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, glib2, libiconv, gcc, make, zlib
PreReq:       OpenPKG, openpkg >= 20040130, glib2, libiconv
AutoReq:      no
AutoReqProv:  no

%description
    The GMime suite provides a core library and set of utilities which
    may be used for the creation and parsing of messages using the
    Multipurpose Internet Mail Extension (MIME).

%track
    prog gmime = {
        version   = %{version}
        url       = http://spruce.sourceforge.net/gmime/sources/
        regex     = (v\d+\.\d+)
        url       = http://spruce.sourceforge.net/gmime/sources/__NEWVER__/
        regex     = gmime-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    case "%{l_platform -t}" in
        *-freebsd* ) CPPFLAGS="%{l_cppflags} -U_POSIX_SOURCE" ;;
        *          ) CPPFLAGS="%{l_cppflags}" ;;
    esac
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="$CPPFLAGS" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --datadir=%{l_prefix}/share/gmime \
        --with-glib-prefix=%{l_prefix} \
        --with-libiconv-prefix=%{l_prefix} \
        --disable-gtk-doc \
        --disable-mono \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} subst -e 's;gtkdoc-fixxref;true;g' doc/Makefile
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix} \
        datadir=$RPM_BUILD_ROOT%{l_prefix}/share/gmime
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/uu*
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/gmime
    mv $RPM_BUILD_ROOT%{l_prefix}/include/gmime-*/gmime \
       $RPM_BUILD_ROOT%{l_prefix}/include/gmime
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/include/gmime-*
    %{l_shtool} subst \
        -e 's;/include/gmime-[0-9.]*;/include;g' \
        $RPM_BUILD_ROOT%{l_prefix}/bin/gmime-config
    %{l_shtool} subst \
        -e 's;includedir}/gmime-[0-9.]*;includedir};g' \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig/gmime*.pc
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/lib/pkgconfig'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

