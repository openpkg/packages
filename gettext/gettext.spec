##
##  gettext.spec -- OpenPKG RPM Specification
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
Name:         gettext
Summary:      GNU National Language Support (NLS) Toolkit
URL:          http://www.gnu.org/software/gettext/
Vendor:       Free Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Converter
License:      GPL
Version:      0.14.1
Release:      20040526

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/gettext/gettext-%{version}.tar.gz
Patch0:       gettext.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, libiconv, make, automake
PreReq:       OpenPKG, openpkg >= 20040130, libiconv
AutoReq:      no
AutoReqProv:  no

%description
    Gettext is the GNU toolkit for National Language Support (NLS).

%track
    prog gettext = {
        version   = %{version}
        url       = ftp://ftp.gnu.org/gnu/gettext/
        regex     = gettext-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    #   strip Automake version numbers from binaries
    %{l_shtool} subst \
        -e 's;-${am__api_version};;g' \
        `find . -name configure`
    #   remove part that conflicts with libiconv
    %{l_shtool} subst \
        -e '/localcharset.\$lo/d' \
        gettext-runtime/intl/Makefile.in
    %{l_shtool} subst \
        -e 's;\(SUBDIRS.*=.*\)intl-java ;\1;' \
        gettext-runtime/Makefile.in gettext-tools/Makefile.in
    ( echo 'ac_cv_prog_HAVE_GCJ_IN_PATH=${ac_cv_prog_HAVE_GCJ_IN_PATH=no}'
      echo 'ac_cv_prog_HAVE_JAVAC_IN_PATH=${ac_cv_prog_HAVE_JAVAC_IN_PATH=no}'
      echo 'ac_cv_prog_HAVE_JIKES_IN_PATH=${ac_cv_prog_HAVE_JIKES_IN_PATH=no}'
      echo 'ac_cv_prog_JAR=${ac_cv_prog_JAR=no}'
    ) >config.cache
    cp config.cache gettext-runtime/config.cache
    cp config.cache gettext-tools/config.cache

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-libiconv-prefix=%{l_prefix} \
        --with-included-gettext \
        --disable-csharp \
        --disable-shared
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT" \
        DESTDIR=$RPM_BUILD_ROOT
    mv  $RPM_BUILD_ROOT%{l_prefix}/share/man $RPM_BUILD_ROOT%{l_prefix}/man
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/charset.alias
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/gettext/projects
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/locale
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/xemacs
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/libgettext*.la
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* 2>/dev/null || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

