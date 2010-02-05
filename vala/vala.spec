##
##  vala.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2010 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_major 0.7
%define       V_minor 10

#   package information
Name:         vala
Summary:      C#-Style High-Level Language for C/GObject
URL:          http://www.vala-project.org/
Vendor:       Joerg Billeter, Raffaele Sandrini
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      LGPL
Version:      %{V_major}.%{V_minor}
Release:      20100205

#   list of sources
Source0:      ftp://ftp.gnome.org/pub/GNOME/sources/vala/%{V_major}/vala-%{version}.tar.bz2
Patch0:       vala.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, make, gcc, flex, bison
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  glib2
PreReq:       glib2
AutoReq:      no
AutoReqProv:  no

%description
    Vala is a programming language that aims to bring modern programming
    language features to C developers without imposing any additional
    runtime requirements and without using a different ABI compared to
    applications and libraries written in C. The Vala compiler is a
    self-hosting compiler that translates Vala source code into C source
    and header files. It uses GLib's GObject type system to create
    classes and interfaces declared in the Vala source code. The syntax
    of Vala is similar to C#, modified to better fit the GObject type
    system. Vala supports modern language features as the following:
    interfaces, properties, signals, foreach, lambda expressions, type
    inference for local variables, generics, non-null types, assisted
    memory management and exception handling.

    Vala is designed to allow access to existing C libraries, especially
    GObject-based libraries, without the need for runtime bindings.
    Each to be used library requires a Vala API file at compile-time,
    containing the class and method declarations in Vala syntax. Using
    classes and methods written in Vala from an application written in C
    is not difficult. The Vala library only has to install the generated
    header files and C applications may then access the GObject-based
    API of the Vala library as usual.

%track
    prog vala = {
        version   = %{version}
        url       = http://live.gnome.org/Vala/Release
        regex     = vala-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --enable-vapigen \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/devhelp
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

