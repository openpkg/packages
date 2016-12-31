##
##  fann.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_opkg   2.2.0
%define       V_dist   2.2.0
%define       V_subdir 2.2.0

#   package information
Name:         fann
Summary:      Fast Artificial Neural Network Library
URL:          http://fann.sourceforge.net/
Vendor:       S. Nissen, E. Nemerson
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Algorithm
License:      GPL
Version:      %{V_opkg}
Release:      20160323

#   list of sources
Source0:      http://download.sourceforge.net/fann/FANN-%{V_dist}-Source.zip
Patch0:       fann.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, cmake
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Fann is a C library implementing multilayer feedforward networks
    with support for both fully connected and sparse connected networks.
    Fann offers support for execution in fixed point arithmetic to allow
    for fast execution on systems with no floating point processor. To
    overcome the problems of integer overflow, the library calculates
    a position of the decimal point after training and guarantees
    that integer overflow can not occur with this decimal point. The
    library is designed to be fast, versatile and easy to use. Several
    benchmarks have been executed to test the performance of the
    library. The results show that the Fann library is significantly
    faster than other libraries on systems without a floating point
    processor, while the performance was comparable to other highly
    optimized libraries on systems with a floating point processor.

%track
    prog fann = {
        version   = %{V_dist}
        url       = http://sourceforge.net/projects/fann/files/
        regex     = FANN-(__VER__)-Source\.zip
    }

%prep
    %setup -q -n FANN-%{V_dist}-Source
    %patch -p0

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
        -DCMAKE_CXX_FLAGS="%{l_cxxflags}" \
        -DBUILD_SHARED_LIBS=OFF \
        ..
    %{l_make} %{l_mflags -O}

%install
    ( cd build
      %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

