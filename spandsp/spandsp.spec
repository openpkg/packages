##
##  spandsp.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2009 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_major  0.0.6
%define       V_minor  pre11
%define       V_subdir 0.0.6

#   package information
Name:         spandsp
Summary:      Digital Signal Processing (DSP) Library
URL:          http://www.soft-switch.org/
Vendor:       Steve Underwood
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        VoIP
License:      GPL
Version:      %{V_major}%{V_minor}
Release:      20090502

#   list of sources
Source0:      http://www.soft-switch.org/downloads/spandsp/spandsp-%{version}.tgz
Patch0:       spandsp.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  tiff, jpeg, zlib, fftw
PreReq:       tiff, jpeg, zlib, fftw
AutoReq:      no
AutoReqProv:  no

%description
    SpanDSP is a library for Digital Signal Processing (DSP) as used in
    many Audio and especially VoIP applications.

%track
    prog spandsp = {
        version   = %{version}
        url       = http://www.soft-switch.org/downloads/spandsp/
        regex     = spandsp-(__VER__)\.tgz
    }

%prep
    %setup -q -n spandsp-%{V_subdir}
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags tiff .}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-ljpeg -lz" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-doc \
        --disable-tests \
        --disable-itutests \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

