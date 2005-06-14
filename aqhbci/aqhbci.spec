##
##  aqhbci.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2005 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <http://engelschall.com/>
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
%define       V_aqhbci    1.0.10beta
%define       V_openhbci2 1.9.2
%define       V_openhbci1 0.9.17

#   package information
Name:         aqhbci
Summary:      German HomeBanking Computer Interface (HBCI) Libraries
URL:          http://www.aquamaniac.de/aqbanking/
Vendor:       Martin Preuß
Packager:     OpenPKG
Distribution: OpenPKG
Class:        EVAL
Group:        Finance
License:      GPL
Version:      %{V_aqhbci}
Release:      20050614

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/aqhbci/aqhbci-%{V_aqhbci}.tar.gz
Source1:      http://osdn.dl.sourceforge.net/openhbci/openhbci2-%{V_openhbci2}.tar.gz
Source2:      http://osdn.dl.sourceforge.net/openhbci/openhbci-%{V_openhbci1}-2.tar.gz
Patch0:       aqhbci.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  aqbanking, libiconv
PreReq:       aqbanking, libiconv
AutoReq:      no
AutoReqProv:  no

%description
    HBCI is a bank-independent online banking standard, developed by the
    German Central Banking Committee ZKA (Zentraler Kredit-Ausschuss).
    It is a publicly available specification that defines the
    communication between online banking applications and the credit
    institutes' servers. AqHBCI (and its predecessor OpenHBCI) is an
    Open Source client-side implementation of the HBCI specification.
    It is implemented as an AqBanking backend for supporting HBCI with
    these security media: DDV chipcard (DES-DES-Method), RSA chipcard
    (RSA-DES-Method, cards sold by Matrica), OpenHBCI keyfile (either
    OpenHBCI 1 or 2) and PIN/TAN (PIN/TAN mode using HTTP over SSL).

    This package contains both the OpenHBCI 1, OpenHBCI 2 and AqHBCI
    vendor solutions.

%track
    prog aqhbci = {
        version   = %{V_aqhbci}
        url       = http://prdownloads.sourceforge.net/aqhbci/
        regex     = aqhbci-(__VER__)\.tar\.gz
    }
    prog aqhbci:openhbci2 = {
        version   = %{V_openhbci2}
        url       = http://prdownloads.sourceforge.net/openhbci/
        regex     = openhbci2-(\d+\.\d+\.\d+)\.tar\.gz
    }
    prog aqhbci:openhbci1 = {
        version   = %{V_openhbci1}
        url       = http://prdownloads.sourceforge.net/openhbci/
        regex     = openhbci-(\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %patch -p0 -d aqhbci-%{V_aqhbci}

%build
    #   build OpenHBCI v1 (ancient)
    ( cd openhbci-%{V_openhbci1}
      CC="%{l_prefix}/bin/gcc" \
      CXX="%{l_prefix}/bin/g++" \
      CFLAGS="%{l_cflags -O}" \
      CXXFLAGS="%{l_cxxflags -O}" \
      CPPFLAGS="%{l_cppflags}" \
      LDFLAGS="%{l_ldflags}" \
      ./configure \
          --prefix=%{l_prefix} \
          --with-plugin-path=%{l_prefix}/lib/openhbci/plugins \
          --with-openssl-includes=%{l_prefix}/include \
          --with-openssl-libs=%{l_prefix}/lib \
          --enable-shared \
          --enable-static
      %{l_make} %{l_mflags}
    ) || exit $?

    #   build OpenHBCI v2 (intermediate)
    ( cd openhbci2-%{V_openhbci2}
      %{l_shtool} subst \
          -e 's;^\(hbcixml_LDADD =\);\1 -static ;g' \
          src/tools/hbcixml/Makefile.in
      CC="%{l_prefix}/bin/gcc" \
      CXX="%{l_prefix}/bin/g++" \
      CFLAGS="%{l_cflags -O}" \
      CXXFLAGS="%{l_cxxflags -O}" \
      CPPFLAGS="%{l_cppflags}" \
      LDFLAGS="%{l_ldflags}" \
      ./configure \
          --prefix=%{l_prefix} \
          --with-plugin-path=%{l_prefix}/lib/openhbci2/plugins \
          --with-xmldata-dir=%{l_prefix}/share/openhbci2/xmldata \
          --with-gwen-dir=%{l_prefix} \
          --with-openssl-includes=%{l_prefix}/include \
          --with-openssl-libs=%{l_prefix}/lib \
          --enable-shared \
          --enable-static
      %{l_make} %{l_mflags}
    ) || exit $?

    #   build AqHBCI (newest, based on OpenHBCI v2)
    ( cd aqhbci-%{V_aqhbci}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="%{l_cppflags}" \
      LDFLAGS="%{l_ldflags}" \
      ./configure \
          --prefix=%{l_prefix} \
          --enable-gwenhywfar \
          --enable-aqbanking \
          --with-gwen-dir=%{l_prefix} \
          --with-aqbanking-dir=%{l_prefix} \
          --disable-nls \
          --enable-shared \
          --enable-static
      %{l_make} %{l_mflags}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT

    #   install OpenHBCI v1
    ( cd openhbci-%{V_openhbci1}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
      strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
      rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/openhbci/plugins/*/*/*.a
      mv $RPM_BUILD_ROOT%{l_prefix}/lib/*.so* \
         $RPM_BUILD_ROOT%{l_prefix}/lib/openhbci/
    ) || exit $?

    #   install OpenHBCI v2
    ( cd openhbci2-%{V_openhbci2}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
      strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
      rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/openhbci2/plugins/*/*/*.a
      mv $RPM_BUILD_ROOT%{l_prefix}/lib/*.so* \
         $RPM_BUILD_ROOT%{l_prefix}/lib/openhbci2/
      mv $RPM_BUILD_ROOT%{l_prefix}/bin/hbcixml \
         $RPM_BUILD_ROOT%{l_prefix}/bin/openhbci2-hbcixml
    ) || exit $?

    #   install AqHBCI
    ( cd aqhbci-%{V_aqhbci}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
      strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
      rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/aqhbci/plugins/2/media/*.a
      rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/aqbanking/plugins/0/providers/*.a
      mv $RPM_BUILD_ROOT%{l_prefix}/lib/*.so* \
         $RPM_BUILD_ROOT%{l_prefix}/lib/aqhbci/
      mv $RPM_BUILD_ROOT%{l_prefix}/bin/hbcixml2 \
         $RPM_BUILD_ROOT%{l_prefix}/bin/aqhbci-hbcixml
    ) || exit $?

    #   post-adjust installation
    %{l_shtool} subst \
        -e 's;^\(dlname=.\).*\(.\)$;\1\2;' \
        -e 's;^\(library_names=.\).*\(.\)$;\1\2;' \
        $RPM_BUILD_ROOT%{l_prefix}/lib/lib*.la

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
       %{l_files_std} \
       '%not %dir %{l_prefix}/share/aclocal'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

