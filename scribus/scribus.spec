##
##  scribus.spec -- OpenPKG RPM Specification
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
Name:         scribus
Summary:      Desktop Publishing Application
URL:          http://www.scribus.org.uk/
Vendor:       Franz Schmid
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Editor
License:      GPL
Version:      1.1.5
Release:      20040227

#   package options
%option       with_python  no

#   list of sources
Source0:      http://web2.altmuehlnet.de/fschmid/scribus-%{version}.tar.gz
Patch0:       scribus.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, qt, freetype, libart
BuildPreReq:  ghostscript, png, jpeg, tiff, zlib, pkgconfig
PreReq:       OpenPKG, openpkg >= 20040130, qt, freetype, libart
PreReq:       ghostscript, png, jpeg, tiff, zlib
%if "%{with_python}" == "yes"
BuildPreReq:  python
PreReq:       python
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Scribus is a Layout program similar to QuarkXPress, Adobe® PageMaker,
    or Adobe® InDesign. It has the ability to layout newsletters, create
    corporate stationery, small posters and other documents which need
    flexible layout and/or the ability to output to professional quality
    imagesetting equipment. Graphic formats which can be placed include
    EPS, JPEG, PNG, and XPM. Scribus also offers more advanced professional
    publishing features, such as CMYK color, easy PDF creation, Encapsulated
    Postscript import/export and creation of color separations.

%track
    prog scribus = {
        version   = %{version}
        url       = http://web2.altmuehlnet.de/fschmid/download.html
        regex     = scribus-(\d+\.\d+\.\d+).tar.gz
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e 's;$(prefix);$(DESTDIR)$(prefix);' \
        scribus/Makefile.in \
        scribus/dicts/Makefile.in \
        scribus/icons/Makefile.in \
        scribus/libpdf/Makefile.in \
        scribus/libpostscript/Makefile.in \
        scribus/profiles/Makefile.in \
        scribus/qm/Makefile.in
    %{l_shtool} subst \
        -e 's; ! -f $libstdcpp;;g' \
        configure
    %{l_shtool} subst \
        -e 's;u_int\([0-9]*\)_t;uint\1_t;g' \
        scribus/*.cpp \
        scribus/*.h
%if "%{with_python}" == "yes"
%else
    %{l_shtool} subst \
        -e 's;^\(SUBDIRS =.*\) scriptplugin\(.*\)$;\1\2;' \
        scribus/plugins/Makefile.in
%endif

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O} `%{l_prefix}/bin/pkg-config --cflags-only-other qt`" \
    CXXFLAGS="%{l_cxxflags -O} `%{l_prefix}/bin/pkg-config --cflags-only-other qt`" \
    CPPFLAGS="%{l_cppflags tiff} `%{l_prefix}/bin/pkg-config --cflags-only-I qt`" \
    LDFLAGS="%{l_ldflags} `%{l_prefix}/bin/pkg-config --libs-only-L qt`" \
    LIBS="$LIBS `%{l_prefix}/bin/pkg-config --libs-only-l --libs-only-other qt`" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-threading \
        --disable-shared \
        --enable-static \
        --with-x \
        --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
        --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir`\
        --with-qt-dir=%{l_prefix} \
        --with-qt-includes=%{l_prefix}/include/qt/ \
        --with-qt-libraries=%{l_prefix}/lib/
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

