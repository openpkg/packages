##
##  ragel7.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2016 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         ragel7
Summary:      Ragel State Machine Compiler
URL:          http://www.colm.net/open-source/ragel/
Vendor:       Adrian Thurston
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        CompilerCompiler
License:      GPL
Version:      7.0.0.7
Release:      20160712

#   list of sources
Source0:      http://www.colm.net/files/ragel/ragel-%{version}.tar.gz
Patch0:       ragel7.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc, make, flex, bison, gperf, colm, kelbt, ragel
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Ragel compiles finite state machines from regular languages into
    runnable C code. Ragel state machines can not only recognize byte
    sequences as regular expression machines do, but can also execute
    code at arbitrary points in the recognition of a regular language.
    When you wish to write down a regular language you start with some
    simple regular language and build a bigger one using the regular
    language operators union, concatenation, kleene star, intersection
    and subtraction. This is precisely the way you describe to Ragel
    how to compile your finite state machines. Ragel also understands
    operators that insert function calls into machines and operators
    that control any non-determinism in machines.

%track
    prog ragel7 = {
        version   = %{version}
        url       = http://www.colm.net/open-source/ragel/
        regex     = ragel-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n ragel-%{version}
    %patch -p0

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --with-ragel=%{l_prefix} \
        --with-colm=%{l_prefix} \
        --with-kelbt=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    mv  $RPM_BUILD_ROOT%{l_prefix}/bin/ragel \
        $RPM_BUILD_ROOT%{l_prefix}/bin/ragel7
    mv  $RPM_BUILD_ROOT%{l_prefix}/man/man1/ragel.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/ragel7.1
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

