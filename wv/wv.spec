##
##  wv.spec -- OpenPKG RPM Specification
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
Name:         wv
Summary:      Microsoft Word document conversion library
URL:          http://wvware.sourceforge.net/
Vendor:       The wvWare Project
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Converter
License:      GPL
Version:      1.0.2
Release:      20041215

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/sourceforge/wvware/wv-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130, tetex
BuildPreReq:  imagemagick, zlib, png, libwmf, glib, libxml, libiconv
PreReq:       imagemagick, zlib, png, libwmf, glib, libxml, libiconv
AutoReq:      no
AutoReqProv:  no

%description
    Wv is a library which allows access to Microsoft Word files. It can load
    and parse Word 2000, 97, 95 and 6 file formats (these are the file formats
    known internally as Word 9, 8, 7 and 6). There is some support for reading
    earlier formats as well: Word 2 docs are converted to plain text.

%track
    prog wv = {
        comment   = "tho:15.12.04: subtree oledecod missing from distribution"
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/wvware/
        regex     = wv-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    LDFLAGS="%{l_ldflags}" \
    XML2_CONFIG=%{l_prefix}/bin/xml2-config \
    GLIB_CONFIG=%{l_prefix}/bin/glib-config \
    LIBWMF_CONFIG=%{l_prefix}/bin/libwmf-config \
    ./configure \
        --prefix=%{l_prefix} \
        --with-x \
        --x-includes=`%{l_rc} --query x11_incdir` \
        --x-libraries=`%{l_rc} --query x11_libdir` \
        --with-exporter \
        --with-zlib=%{l_prefix} \
        --with-png=%{l_prefix} \
        --with-libwmf=%{l_prefix} \
        --with-Magick=%{l_prefix} \
        --with-glib=%{l_prefix} \
        --with-libxml2=libxml2 \
        --with-libiconv=%{l_prefix} \
        --enable-static \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR="$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

