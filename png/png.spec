##
##  png.spec -- OpenPKG RPM Specification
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
Name:         png
Summary:      Portable Network Graphics (PNG) Image Format Library
URL:          http://www.libpng.org/pub/png/
Vendor:       Greg Roelofs
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Graphics
License:      BSD
Version:      1.2.8
Release:      20050216

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/sourceforge/libpng/libpng-%{version}.tar.gz
Patch0:       png.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, zlib
PreReq:       OpenPKG, openpkg >= 20040130, zlib
AutoReq:      no
AutoReqProv:  no

%description
    The Portable Network Graphics (PNG) format is a image format with
    lossless compression. It was designed to replace the older and
    simpler GIF format and, to some extent, the much more complex TIFF
    format. PNG supports up to 48-bit truecolor or 16-bit grayscale
    saving, alpha channels (variable transparency), gamma correction
    (cross-platform control of image brightness), and two-dimensional
    interlacing (a method of progressive display).

%track
    prog png = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/libpng/
        regex     = libpng-(\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -n libpng-%{version}
    %patch -p0

%build
    %{l_make} %{l_mflags} \
        -f scripts/makefile.std \
        CC="%{l_cc}" \
        ZLIBINC=%{l_prefix}/include \
        ZLIBLIB=%{l_prefix}/lib \
        libpng.a

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix} \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig
    %{l_make} %{l_mflags} \
        -f scripts/makefile.std \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        install
    %{l_shtool} install -c -m 644 \
        -e 's;@PREFIX@;%{l_prefix};g' \
        -e 's;libpng12;libpng;g' \
        -e 's;-lpng12;-lpng;g' \
        -e 's;/libpng12;;g' \
        scripts/libpng.pc.in \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig/libpng.pc
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/lib/pkgconfig'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

