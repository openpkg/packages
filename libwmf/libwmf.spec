##
##  libwmf.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2002 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2002 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2002 Ralf S. Engelschall <rse@engelschall.com>
##
##  Permission to use, copy, modify, and distribute this software for
##  any purpose with or without fee is hereby granted, provided that
##  the above copyright notice and this permission notice appear in all
##  copies.
##
##  THIS SOFTWARE IS PROVIDED AS IS'' AND ANY EXPRESSED OR IMPLIED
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
Name:         libwmf
Summary:      Windows Metafile Format (WMF) Library
URL:          http://wvware.sourceforge.net/libwmf.html
Vendor:       Francis James Franklin
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Graphics
License:      LGPL
Version:      0.2.8
Release:      20021212

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/sourceforge/wvware/libwmf-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, libxml, freetype, zlib, png, jpeg, gd
PreReq:       OpenPKG, openpkg >= 20020206, libxml, freetype, zlib, png, jpeg, gd
AutoReq:      no
AutoReqProv:  no

%description
    libwmf is a library for reading vector images in native Windows
    Metafile Format (WMF) and for either (a) displaying them in, e.g.,
    an X window; or (b) converting them to more standard/open file
    formats such as, e.g., the W3C's XML-based Scaleable Vector Graphic
    (SVG) format.

    Options: none

%prep
    %setup -q

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-docdir=%{l_prefix}/share/libwmf \
        --with-libxml2=%{l_prefix} \
        --with-freetype=%{l_prefix} \
        --with-zlib=%{l_prefix} \
        --with-png=%{l_prefix} \
        --with-jpeg=%{l_prefix} \
        --with-sys-gd=%{l_prefix} \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

