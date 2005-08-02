##
##  libextractor.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         libextractor
Summary:      File Extraction and Classification Library
URL:          http://ovmj.org/libextractor/
Vendor:       Christian Grothoff & Vids Samanta
Packager:     OpenPKG
Distribution: OpenPKG
Class:        EVAL
Group:        Filesystem
License:      GPL
Version:      0.5.2
Release:      20050802

#   list of sources
Source0:      http://ovmj.org/libextractor/download/libextractor-%{version}.tar.gz
Patch0:       libextractor.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gettext, libiconv, libtool, gcc
PreReq:       OpenPKG, openpkg >= 20040130, gettext, libiconv, libtool
AutoReq:      no
AutoReqProv:  no

%description
    libextractor is a library used to extract meta-data from files of
    arbitrary type. It is designed to use helper-libraries to perform
    the actual extraction, and to be trivially extendable by linking
    against external extractors for additional file types. Currently,
    it supports the formats HTML, PDF, PS, MP3, OGG, WAV, JPEG, GIF,
    PNG, TIFF, RPM, ZIP, ELF, REAL, RIFF (AVI), MPEG, QT and ASF. Also,
    various additional MIME types are detected.

%track
    prog libextractor = {
        version   = %{version}
        url       = http://gnunet.org/libextractor/download.php3
        regex     = libextractor-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e 's;\(dlflag = \)-ldl;\1;' \
        src/main/Makefile.in
    %{l_shtool} subst \
        -e 's;@LIBICONV@;;' \
        -e 's;@LTLIBINTL@ @LIBS@;@LIBS@;' \
        src/plugins/Makefile.in src/plugins/*/Makefile.in

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --libdir=%{l_prefix}/lib/libextractor \
        --enable-shared \
        --enable-static \
        --with-libintl-prefix=%{l_prefix}
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/libextractor/libextractor_*.a
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/libextractor/libextractor.so*
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/libextractor/libextractor.la
    mv  $RPM_BUILD_ROOT%{l_prefix}/lib/libextractor/libextractor.a \
        $RPM_BUILD_ROOT%{l_prefix}/lib/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

