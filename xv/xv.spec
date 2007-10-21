##
##  xv.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
%define       V_base    3.10a
%define       V_patches 20070520

#   package information
Name:         xv
Summary:      X Window System Graphics Viewer
URL:          http://www.trilon.com/xv/
Vendor:       John Bradley
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        XWindow
License:      XV
Version:      %{V_base}.%{V_patches}
Release:      20071021

#   list of sources
Source0:      ftp://ftp.cis.upenn.edu/pub/xv/xv-%{V_base}.tar.gz
Source1:      http://osdn.dl.sourceforge.net/png-mng/xv-%{V_base}-jumbo-patches-%{V_patches}.tar.gz
Patch0:       xv.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, sed
PreReq:       OpenPKG, openpkg >= 20040130, gzip
BuildPreReq:  X11, jpeg, jasper, png, zlib, tiff
PreReq:       X11, jpeg, jasper, png, zlib, tiff
AutoReq:      no
AutoReqProv:  no

%description
    XV is an interactive image manipulation program for the X Window
    System. It can operate on images in the GIF, JPEG, TIFF, PBM, PGM,
    PPM, XPM, X11 bitmap, Sun Rasterfile, Targa, RLE, RGB, BMP, PCX,
    FITS, and PM formats on all known types of X displays. It can
    generate PostScript files, and if you have Ghostscript installed, it
    can also display them.

%track
    prog xv = {
        version   = %{V_base}
        url       = http://www.trilon.com/xv/downloads.html
        regex     = xv-(\d+\.\d+[a-z]?)\.tar\.gz
    }
    prog xv:patchset = {
        version   = %{V_patches}
        url       = http://prdownloads.sourceforge.net/png-mng/
        regex     = xv-%{V_base}-jumbo-patches-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n xv-%{V_base}
    %setup -q -n xv-%{V_base} -T -D -b 1
    %{l_patch} -p1 -b <../xv-%{V_base}-jumbo-fix-enh-patch-%{V_patches}.txt
    %patch -p0

    #   use our own gunzip command
    %{l_shtool} subst \
        -e 's;#undef USE_GUNZIP;#define USE_GUNZIP;' \
        -e 's;#    define GUNZIP "/usr/local/bin/gunzip -q";#define GUNZIP "%{l_prefix}/bin/gunzip -q";' \
        config.h

    #   use our own JPEG, TIFF and PNG libraries
    %{l_shtool} subst \
        -e 's;\(\tcd $(JPEGDIR)\).*;;' \
        -e 's;\(\t( cd $(TIFFDIR) \;\).*;;' \
        -e 's;\(PREFIX = \).*;\1%{l_prefix};' \
        -e 's;\(JPEGINC = -I\)$(JPEGDIR)/include;\1%{l_prefix}/include;' \
        -e 's;\(JPEGLIB = \)$(JPEGDIR)\(/libjpeg.a\);\1%{l_prefix}/lib\2;' \
        -e 's;\(JP2KINC = -I\).*;\1%{l_prefix}/include;' \
        -e 's;\(JP2KLIB = \).*;\1%{l_prefix}/lib/libjasper.a;' \
        -e 's;\(PNGINC = -I\)$(PNGDIR)/include;\1%{l_prefix}/include;' \
        -e 's;\(PNGLIB = -L\)$(PNGDIR)\(.*\);\1%{l_prefix}/lib\2;' \
        -e 's;\(ZLIBINC = -I\)$(ZLIBDIR)/include;\1%{l_prefix}/include;' \
        -e 's;\(ZLIBLIB = -L\)$(ZLIBDIR)\(.*\);\1%{l_prefix}/lib\2;' \
        -e 's;\(TIFFINC = -I\)$(TIFFDIR)/include;\1%{l_prefix}/include/tiff;' \
        -e 's;\(TIFFLIB = \)$(TIFFDIR)\(/libtiff.a\);\1%{l_prefix}/lib\2;' \
        Makefile

%build
    #   build package
    CCOPTS="-O"
    CCOPTS="$CCOPTS -I`%{l_rc} --query x11_incdir`"
    CCOPTS="$CCOPTS -L`%{l_rc} --query x11_libdir`"
    JPEGLIB=%{l_prefix}/lib/libjpeg.a
    %{l_make} %{l_mflags} CCOPTS="$CCOPTS"

%install
    rm -rf $RPM_BUILD_ROOT

    #   create hierarchy
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/share \
        $RPM_BUILD_ROOT%{l_prefix}/share/xv \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1

    #   install package
    CCOPTS="-O"
    CCOPTS="$CCOPTS -I`%{l_rc} --query x11_incdir`"
    CCOPTS="$CCOPTS -L`%{l_rc} --query x11_libdir`"
    JPEGLIB=%{l_prefix}/lib/libjpeg.a
    %{l_make} %{l_mflags} install \
        CCOPTS="$CCOPTS" \
        PREFIX=$RPM_BUILD_ROOT%{l_prefix} \
        BINDIR=$RPM_BUILD_ROOT%{l_prefix}/bin \
        LIBDIR=$RPM_BUILD_ROOT%{l_prefix}/share/xv \
        DOCDIR=$RPM_BUILD_ROOT%{l_prefix}/share/xv \
        MANSUF=1 MANDIR=$RPM_BUILD_ROOT%{l_prefix}/man/man1

    #   strip binaries
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* 2>/dev/null || true

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

