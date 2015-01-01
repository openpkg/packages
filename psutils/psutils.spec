##
##  psutils.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2015 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_psutils 1.23
%define       V_gnulib  20141214

#   package information
Name:         psutils
Summary:      Postscript Utilities
URL:          https://github.com/rrthomas/psutils
Vendor:       Angus Duggan et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Postscript
License:      GPL
Version:      %{V_psutils}
Release:      20141216

#   list of sources
Source0:      https://github.com/rrthomas/psutils/archive/v%{V_psutils}.tar.gz
Source1:      http://download.openpkg.org/components/versioned/gnulib/gnulib-%{V_gnulib}.tar.bz2

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20120101, automake, autoconf, libtool
PreReq:       OpenPKG, openpkg >= 20120101
BuildPreReq:  perl
PreReq:       perl

%description
    Various utilties for manipulating Postscript files.

%track
    prog psutils:psutils = {
        version   = %{V_psutils}
        url       = https://github.com/rrthomas/psutils/releases
        regex     = v(__VER__)\.tar\.gz
    }
    prog psutils:gnulib = {
        version   = %{V_gnulib}
        url       = http://download.openpkg.org/components/versioned/gnulib/
        regex     = gnulib-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q -n psutils-%{version}
    %setup -q -T -D -a 1

%build
    %{l_shtool} subst \
        -e 's;#!/usr/bin/env perl;%{l_prefix}/bin/perl;g' \
        extractres includeres psjoin
    ./bootstrap \
        --skip-git \
        --gnulib-srcdir=gnulib
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* 2>/dev/null || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

