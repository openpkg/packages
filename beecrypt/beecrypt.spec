##
##  beecrypt.spec -- OpenPKG RPM Specification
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
Name:         beecrypt
Summary:      Cryptography Library
URL:          http://www.virtualunlimited.com/products/beecrypt/
Vendor:       Virtual Unlimited, Inc.
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Cryptography
License:      LGPL
Version:      4.1.1
Release:      20041221

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/beecrypt/beecrypt-%{version}.tar.gz
Patch0:       beecrypt.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    BeeCrypt is an open source cryptography library that contains
    highly optimized C and assembler implementations of many well-known
    algorithms including Blowfish, MD5, SHA-1, Diffie-Hellman, and
    ElGamal (full list). Unlike some other crypto libraries, BeeCrypt is
    not designed to solve one specific problem, like file encryption,
    but to be a general purpose toolkit which can be used in a variety
    of applications.

%track
    prog beecrypt = {
        version   = %{version}
        comment   = "msvb: 4.1.2, seems the developers forgot to distribute sha_k.h"
        url       = http://prdownloads.sourceforge.net/beecrypt/
        regex     = beecrypt-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
       -e 's;cppglue\.lo;;g' \
       -e 's;cppglue\.cxx;;g' \
       -e '/^CXX = /s;@CXX@;@CC@;g' \
       Makefile.in
    %{l_shtool} subst \
        -e '/LINENO: error: C[+]* preprocessor/{N;N;N;N;s/.*/:/;}' \
        configure

%build
    ( echo 'ac_cv_have_dev_dsp=no'
      echo 'ac_cv_have_dev_audio=no'
      echo 'ac_cv_func_gettimeofday=yes'
      echo 'bc_cv_as_noexecstack=no'
    ) >config.cache
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --cache-file=./config.cache \
        --prefix=%{l_prefix} \
        --without-cplusplus \
        --without-java \
        --without-python \
        --disable-threads \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

