##
##  sphinx.spec -- OpenPKG RPM Package Specification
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
%define       V_opkg 5
%define       V_dist 5prealpha

#   package information
Name:         sphinx
Summary:      Speech Recognition Toolkit
URL:          http://cmusphinx.sourceforge.net/
Vendor:       Carnegie Mellon University (CMU)
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Audio
License:      BSD
Version:      %{V_opkg}
Release:      20160522

#   list of sources
Source0:      https://download.sourceforge.net/cmusphinx/sphinxbase-%{V_dist}.tar.gz
Source1:      https://download.sourceforge.net/cmusphinx/pocketsphinx-%{V_dist}.tar.gz
Source2:      https://download.sourceforge.net/cmusphinx/sphinxtrain-%{V_dist}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101
BuildPreReq:  openfst
PreReq:       openfst

%description
    CMU Sphinx collects over 20 years of research. All advantages
    are hard to list, but just to name a few: State of art speech
    recognition algorithms for efficient speech recognition. Sphinx
    tools are designed specifically for low-resource platforms;
    Flexible design; Focus on practical application development and
    not on research; Support for several languages like US English,
    UK English, French, Mandarin, German, Dutch, Russian and ability
    to build a models for others; and wide range of tools for many
    speech-recognition related purposes (keyword spotting, alignment,
    pronuncation evaluation).

%track
    prog sphinx = {
        version   = %{V_dist}
        url       = http://cmusphinx.sourceforge.net/wiki/download
        regex     = files/sphinxbase/([^"]+)
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2

%build
    (   cd sphinxbase-%{V_dist}
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}" \
        CPPFLAGS="%{l_cppflags}" \
        LDFLAGS="%{l_ldflags}" \
        ./configure \
            --prefix=%{l_prefix} \
            --mandir=%{l_prefix}/man \
            --without-python \
            --disable-shared \
            --disable-nls
        %{l_make} %{l_mflags -O}
    ) || exit $?
    (   cd pocketsphinx-%{V_dist}
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}" \
        CPPFLAGS="%{l_cppflags}" \
        LDFLAGS="%{l_ldflags}" \
        ./configure \
            --prefix=%{l_prefix} \
            --mandir=%{l_prefix}/man \
            --with-sphinxbase=`pwd`/../sphinxbase-%{V_dist} \
            --without-python \
            --disable-shared
        %{l_make} %{l_mflags -O}
    ) || exit $?
    (   cd sphinxtrain-%{V_dist}
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}" \
        CPPFLAGS="%{l_cppflags}" \
        LDFLAGS="%{l_ldflags}" \
        ./configure \
            --prefix=%{l_prefix} \
            --mandir=%{l_prefix}/man \
            --with-sphinxbase-source=`pwd`/../sphinxbase-%{V_dist} \
            --with-openfst-includes=%{l_prefix}/include \
            --with-openfst-libs=%{l_prefix}/lib \
            --without-python \
            --disable-shared
        %{l_make} %{l_mflags -O}
    ) || exit $?

%install
    (   cd sphinxbase-%{V_dist}
        %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?
    (   cd pocketsphinx-%{V_dist}
        %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?
    (   cd sphinxtrain-%{V_dist}
        %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

