##
##  vorbis-libs.spec -- OpenPKG RPM Specification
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

#   package version
%define       V_whole     1.0.1
%define       V_libao     0.8.4
%define       V_libogg    1.1
%define       V_libvorbis 1.0.1

#   package information
Name:         vorbis-libs
Summary:      Ogg Vorbis Libraries
URL:          http://www.vorbis.com/
Vendor:       The Ogg Vorbis Project
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Audio
License:      LGPL
Version:      %{V_whole}
Release:      20040207

#   list of sources
Source0:      http://www.xiph.org/ao/src/libao-%{V_libao}.tar.gz
Source1:      http://www.vorbis.com/files/%{V_whole}/unix/libogg-%{V_libogg}.tar.gz
Source2:      http://www.vorbis.com/files/%{V_whole}/unix/libvorbis-%{V_libvorbis}.tar.gz
Patch0:       vorbis-libs.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    These are the Ogg Vorbis core libraries.

%track
    prog vorbis-libs:libao = {
        version   = %{V_libao}
        url       = http://www.xiph.org/ao/
        regex     = libao-(__VER__)\.tar\.gz
    }
    prog vorbis-libs:libogg = {
        version   = %{V_libogg}
        url       = http://www.vorbis.com/files/
        regex     = (\d+\.\d+(\.\d+))
        url       = http://www.vorbis.com/files/__NEWVER__/unix/
        regex     = libogg-(__VER__)\.tar\.gz
    }
    prog vorbis-libs:libvorbis = {
        version   = %{V_libvorbis}
        url       = http://www.vorbis.com/files/
        regex     = (\d+\.\d+(\.\d+))
        url       = http://www.vorbis.com/files/__NEWVER__/unix/
        regex     = libvorbis-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %patch -p0

%build
    #   build libao
    ( cd libao-%{V_libao}
      %{l_shtool} subst \
          -e 's;^\(libao_la_LDFLAGS.*\) -ldl;\1;' \
          src/Makefile.in
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="%{l_cppflags}" \
      LDFLAGS="%{l_ldflags}" \
      ./configure \
          --prefix=%{l_prefix} \
          --disable-esd \
          --enable-shared \
          --enable-static
      %{l_make} %{l_mflags -O}
    ) || exit $?

    #   build libogg
    ( cd libogg-%{V_libogg}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="%{l_cppflags}" \
      LDFLAGS="%{l_ldflags}" \
      ./configure \
          --prefix=%{l_prefix} \
          --disable-shared
      %{l_make} %{l_mflags -O}
    ) || exit $?

    #   build libvorbis
    ogg_libdir="`pwd`/libogg-%{V_libogg}/src"
    ogg_incdir="`pwd`/libogg-%{V_libogg}/include"
    ( cd libvorbis-%{V_libvorbis}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="%{l_cppflags}" \
      LDFLAGS="%{l_ldflags} -L$ogg_libdir/.libs" \
      ./configure \
          --prefix=%{l_prefix} \
          --with-ogg-libraries=$ogg_libdir \
          --with-ogg-includes=$ogg_incdir \
          --disable-shared
      %{l_shtool} subst \
          -e 's;^\(SUBDIRS.*\)examples\(.*\)$;\1 \2;' \
          Makefile
      %{l_make} %{l_mflags -O}
      %{l_shtool} subst \
          -e "s;-L$ogg_libdir/\\.libs/*;;" \
          -e "s;-L$ogg_libdir/*;;" \
          lib/*.la lib/.libs/*.la
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT

    #   install libraries
    ( cd libao-%{V_libao}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
      rm -rf $RPM_BUILD_ROOT%{l_prefix}/lib/*.so* >/dev/null 2>&1 || true
      %{l_shtool} subst \
          -e 's;^\(dlname\)=.*;\1="";' \
          -e 's;^\(library_names\)=.*;\1="";' \
          $RPM_BUILD_ROOT%{l_prefix}/lib/libao.la
    ) || exit $?
    ( cd libogg-%{V_libogg}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?
    ( cd libvorbis-%{V_libvorbis}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?

    #   strip installation
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/share/aclocal'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

