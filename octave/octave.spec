##
##  octave.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         octave
Summary:      High-Level Numerical Computation
URL:          http://www.gnu.org/software/octave/
Vendor:       GNU
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Algorithm
License:      GPL
Version:      4.2.1
Release:      20170409

#   list of sources
Source0:      http://ftp.gnu.org/gnu/octave/octave-%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, gcc::with_fortran = yes
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  pcre, readline, blas, lapack
PreReq:       pcre, readline, blas, lapack

%description
    GNU Octave is a high-level interpreted language, primarily intended
    for numerical computations. It provides capabilities for the
    numerical solution of linear and nonlinear problems, and for
    performing other numerical experiments. It also provides extensive
    graphics capabilities for data visualization and manipulation.
    Octave is normally used through its interactive command line
    interface, but it can also be used to write non-interactive
    programs. The Octave language is quite similar to Matlab so that
    most programs are easily portable.

%track
    prog octave = {
        version   = %{version}
        url       = http://ftp.gnu.org/gnu/octave/
        regex     = octave-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --without-qhull \
        --without-hdf5 \
        --without-z \
        --without-fftw3 \
        --without-fftw3f \
        --with-glpk \
        --with-glpk-includedir=%{l_prefix}/include \
        --with-glpk-libdir=%{l_prefix}/lib \
        --without-curl \
        --without-opengl \
        --without-framework-opengl \
        --without-x \
        --disable-gui \
        --disable-java \
        --disable-shared \
        --disable-nls
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/charset.alias
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

