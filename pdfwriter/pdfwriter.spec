##
##  pdfwriter.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2023 OpenPKG Project <http://openpkg.org/>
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
Name:         pdfwriter
Summary:      PDF Manipulation C/C++ Library
URL:          http://pdfhummus.com/
Vendor:       Gal Kahana
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Print
License:      Apache
Version:      4.1
Release:      20220918

#   list of sources
Source0:      https://github.com/galkahana/PDF-Writer/archive/%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, gcc::with_cxx = yes, cmake
PreReq:       OpenPKG, openpkg >= 20160101

%description
    PDF-Writer is a fast and free C++ Library for Creating, Parsing an
    Manipulating PDF Files and Streams.

%track
    prog pdfwriter = {
        version   = %{version}
        url       = https://github.com/galkahana/PDF-Writer/releases
        regex     = (__VER__)\.tar\.gz
    }

%prep
    %setup -q -n PDF-Writer-%{version}

%build
    mkdir build
    cd build
    cmake \
        -DCMAKE_BUILD_TYPE="Release" \
        -DCMAKE_INSTALL_PREFIX="%{l_prefix}" \
        -DCMAKE_C_COMPILER="%{l_cc}" \
        -DCMAKE_C_FLAGS="%{l_cflags} %{l_cppflags}" \
        -DCMAKE_EXE_LINKER_FLAGS="%{l_ldflags}" \
        -DCMAKE_CXX_COMPILER="%{l_cxx}" \
        -DENABLE_SHARED=OFF \
        ..
    %{l_make} %{l_mflags -O}

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/include/PDFWriter \
        $RPM_BUILD_ROOT%{l_prefix}/lib/PDFWriter
    %{l_shtool} install -c -m 644 \
        PDFWriter/*.h \
        $RPM_BUILD_ROOT%{l_prefix}/include/PDFWriter/
    %{l_shtool} install -c -m 644 \
        build/PDFWriter/libPDFWriter.a \
        build/FreeType/libFreeType.a \
        build/LibAesgm/libLibAesgm.a \
        build/LibJpeg/libLibJpeg.a \
        build/LibPng/libLibPng.a \
        build/LibTiff/libLibTiff.a \
        build/ZLib/libZlib.a \
        $RPM_BUILD_ROOT%{l_prefix}/lib/PDFWriter/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

