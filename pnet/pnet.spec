##
##  pnet.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         pnet
Summary:      DotGNU Portable.NET
URL:          http://www.dotgnu.org/
Vendor:       Southern Storm Software
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Language
License:      GPL
Version:      0.7.4
Release:      20070916

#   package options
%option       with_threads no

#   list of sources
Source0:      http://download.savannah.gnu.org/releases/dotgnu-pnet/pnet-%{version}.tar.gz
Patch0:       pnet.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, make, flex, bison, treecc
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  zlib
PreReq:       zlib
AutoReq:      no
AutoReqProv:  no
Conflicts:    mono
%if "%{with_threads}" == "yes"
Conflicts:    pth::with_pthread = yes
%endif

%description
    The goal of this project is to build a suite of free software
    tools to build and execute .NET applications, including a C#
    compiler, assembler, disassembler, and runtime engine. The initial
    target platform is GNU/Linux, with other platforms to follow in
    the future. DotGNU Portable.NET is part of the DotGNU project,
    built in accordance with the requirements of the GNU Project.
    DotGNU Portable.NET is focused on compatibility with the ECMA
    specifications for CLI.

%track
    prog pnet = {
        version   = %{version}
        url       = http://www.dotgnu.org/pnet-packages.html
        regex     = pnet-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    case "%{l_platform -t}" in
        sun4u-sunos* )
            %patch -p0
        ;;
    esac

%build
    opt=""
    case "%{l_platform -t}" in
        amd64-freebsd* ) opt="--without-libffi --without-libgc" ;;
    esac
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
%if "%{with_threads}" == "yes"
        --enable-threads=posix \
%else
        --disable-threads \
%endif
        --disable-shared \
        $opt
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT" SHELL="%{l_bash}"
    rm -f  $RPM_BUILD_ROOT%{l_prefix}/man/man*/*.gz
    rm -f  $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/gc
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

