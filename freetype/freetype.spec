##
##  freetype.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2001 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2001 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2001 Ralf S. Engelschall <rse@engelschall.com>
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

%define       V_one  1.3.1
%define       V_two  2.0.5

#   package information
Name:         freetype
Summary:      A TrueType Font (TTF) Rendering Library
URL:          http://www.freetype.org/
Vendor:       Free Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG [EXP]
Group:        Graphics
License:      GPL
Version:      %{V_two}
Release:      20011122.0

#   list of sources
Source0:      ftp://ftp.freetype.org/pub/freetype1/freetype-%{V_one}.tar.gz
Source1:      ftp://ftp.freetype.org/pub/freetype2/freetype-%{V_two}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 0.9-20011025.0, make
PreReq:       OpenPKG, openpkg >= 0.9-20011025.0
AutoReq:      no
AutoReqProv:  no

%description
    FreeType is a full-featured rendering library for TrueType Fonts
    (TTF).

%prep
    %setup0 -q -c -n freetype-%{version}
    %setup1 -q -T -D -a 1

%build
    ( cd freetype-%{V_one}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      ./configure \
          --prefix=$RPM_BUILD_ROOT%{l_prefix} \
          --disable-shared \
          --disable-nls 
      %{l_make} %{l_mflags}
    )
    ( cd freetype-%{V_two}
      %{l_make} %{l_mflags} setup \
          CFG="--prefix=$RPM_BUILD_ROOT%{l_prefix}" 
      %{l_make} %{l_mflags}
    )

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd freetype-%{V_one}
      %{l_make} %{l_mflags} install
    )
    ( cd freetype-%{V_two}
      %{l_make} %{l_mflags} install
      %{l_rpmtool} subst \
          's;^\(prefix=\).*;\1%{l_prefix};' \
          -- $RPM_BUILD_ROOT%{l_prefix}/bin/freetype-config
      rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/*.orig
    )
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

