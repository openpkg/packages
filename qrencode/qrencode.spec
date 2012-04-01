##
##  qrencode.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2012 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_qrencode      3.3.0
%define       V_qrencode_php  2010100721_1.1.4

#   package information
Name:         qrencode
Summary:      QR Code Encoding
URL:          http://fukuchi.org/works/qrencode/index.en.html
Vendor:       Kentaro Fukuchi
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Graphics
License:      LGPL
Version:      %{V_qrencode}
Release:      20120401

#   list of sources
Source0:      http://fukuchi.org/works/qrencode/qrencode-%{V_qrencode}.tar.gz
Source1:      http://switch.dl.sourceforge.net/phpqrcode/phpqrcode-%{V_qrencode_php}.zip
Patch0:       qrencode.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, pkgconfig
PreReq:       OpenPKG, openpkg >= 20100101

%description
    QREncode is a C library and tool for genrating QR codes.
    Additionally, a port to PHP is provided, too.

%track
    prog qrencode:qrencode = {
        version   = %{V_qrencode}
        url       = http://fukuchi.org/works/qrencode/index.en.html
        regex     = qrencode-(__VER__)\.tar\.gz
    }
    prog qrencode:qrencode-php = {
        version   = %{V_qrencode_php}
        url       = http://sourceforge.net/projects/phpqrcode/files/releases/
        regex     = phpqrcode-zip/download
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %patch -p0

%build
    ( cd qrencode-%{V_qrencode}
      %{l_shtool} subst \
          -e 's;libpng12;libpng14;g' \
          configure
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="%{l_cppflags}" \
      LDFLAGS="%{l_ldflags}" \
      ./configure \
          --prefix=%{l_prefix} \
          --mandir=%{l_prefix}/man \
          --disable-shared
      %{l_make} %{l_mflags -O}
    ) || exit $?

%install
    ( cd qrencode-%{V_qrencode}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?
    ( cd phpqrcode
      %{l_shtool} mkdir -f -p -m 755 \
          $RPM_BUILD_ROOT%{l_prefix}/lib/php/qrencode
      cp -rp *.php cache \
          $RPM_BUILD_ROOT%{l_prefix}/lib/php/qrencode/
    ) || exit $?
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

