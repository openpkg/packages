##
##  pari.spec -- OpenPKG RPM Specification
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

#   package version
%define       V_major 2.1
%define       V_minor 6

#   package information
Name:         pari
Summary:      GP/PARI number-theory library
URL:          http://pari.math.u-bordeaux.fr/
Vendor:       Henri Cohen et al.
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Algorithm
License:      GPL
Version:      %{V_major}.%{V_minor}
Release:      20041126

#   list of sources
Source0:      http://pari.math.u-bordeaux.fr/pub/pari/unix/pari-%{version}.tgz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    PARI-GP is a software package for computer-aided number theory. It
    consists of a C library, libpari (with optional assembler cores for
    some popular architectures), and of the programmable interactive gp
    calculator. While you can write your own libpari-based programs,
    many people just start up a gp session, or have gp execute their
    scripts.

%track
    prog pari = {
        version   = %{version}
        url       = http://pari.math.u-bordeaux.fr/download.html
        regex     = pari-(\d+\.\d+\.\d+)\.tgz
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e 's;-O3;-O2;g' \
        -e 's;-D__GNUC__;;g' \
        Configure
    %{l_shtool} subst \
        -e 's;^\(install:.*\) install-doc \(.*\);\1 \2;' \
        config/Makefile.SH
    %{l_shtool} subst \
        -e 's;}; double y=log2(10)};' \
        config/has_exp2.c

%build
    #   FIXME: mlelstv: doesn't take advantage of asm kernel (broken on Solaris)
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./Configure \
        --prefix=%{l_prefix} \
        --datadir=%{l_prefix}/share/pari/galdata \
        --miscdir=%{l_prefix}/share/pari \
        --host=none \
        --graphic=none \
        --static
    %{l_make} %{l_mflags -O} gp

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/gp
    mv $RPM_BUILD_ROOT%{l_prefix}/bin/gp-%{V_major} \
       $RPM_BUILD_ROOT%{l_prefix}/bin/gp
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/libpari.a
    mv $RPM_BUILD_ROOT%{l_prefix}/lib/libpari.a.%{V_major} \
       $RPM_BUILD_ROOT%{l_prefix}/lib/libpari.a
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/tex2mail
    rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man1/tex2mail.1
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/pari/[A-Z]*
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/pari/doc
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

