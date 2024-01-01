##
##  duktape.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2024 OpenPKG Project <http://openpkg.org/>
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
Name:         duktape
Summary:      JavaScript Virtual Machine
URL:          http://duktape.org/
Vendor:       Sami Vaarala, Niki Dobrev, Andreas Öman
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      2.7.0
Release:      20220331

#   list of sources
Source0:      http://duktape.org/duktape-%{version}.tar.xz
Source1:      duktape.pc
Patch0:       duktape.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Duktape is an embeddable Javascript engine, with a focus on
    portability and compact footprint. Duktape is easy to integrate into
    a C/C++ project: add duktape.c and duktape.h to your build, and use
    the Duktape API to call Ecmascript functions from C code and vice
    versa.

%track
    prog duktape = {
        version   = %{version}
        url       = http://duktape.org/download.html
        regex     = duktape-(__VER__)\.tar\.xz
    }

%prep
    %setup -q
    %patch -p0

%build
    %{l_make} %{l_mflags} \
        -f Makefile.cmdline \
        CC="%{l_cc} %{l_cflags -O}" \
        PREFIX="%{l_prefix}" \
        duk
    %{l_make} %{l_mflags} \
        -f Makefile.library \
        CC="%{l_cc} %{l_cflags -O}" \
        PREFIX="%{l_prefix}" \
        libduktape.a

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/include \
        $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig
    %{l_shtool} install -c -s -m 755 \
        duk $RPM_BUILD_ROOT%{l_prefix}/bin/duktape
    %{l_shtool} install -c -m 644 \
        src/duktape.h \
        src/duk_config.h \
        $RPM_BUILD_ROOT%{l_prefix}/include/
    %{l_shtool} install -c -m 644 \
        libduktape.a $RPM_BUILD_ROOT%{l_prefix}/lib/
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE duktape.pc} $RPM_BUILD_ROOT%{l_prefix}/lib/pkgconfig/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

