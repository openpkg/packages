##
##  myjit.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         myjit
Summary:      Just-In-Time (JIT) Compilation Library
URL:          http://myjit.sourceforge.net/
Vendor:       Petr Krajca
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        CompilerCompiler
License:      LGPL
Version:      0.5.1.1
Release:      20101011

#   list of sources
Source0:      http://switch.dl.sourceforge.net/myjit/myjit-%{version}.tar.gz
Patch0:       myjit.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, gcc
PreReq:       OpenPKG, openpkg >= 20100101

%description
    MyJIT is a library that allows to generate machine code at run-time
    and afterwards execute this code. The project has started as a
    tool enabling Just-in-Time compilation of the Schemik programming
    language and it was considered as a replacement for the GNU
    lightning library. The main goal was to fix some of its annoying
    features. Therefore, MyJIT has a very similar instruction set as GNU
    lightning, however, it differs in some aspects.

%track
    prog myjit = {
        version   = %{version}
        url       = http://sourceforge.net/projects/myjit/files/
        regex     = myjit-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e 's;key_t;myjit_key_t;g' \
        myjit/llrb.c
    %{l_shtool} subst \
        -e 's;-Wall;;' \
        -e 's;-pedantic;;' \
        Makefile

%build
    %{l_make} %{l_mflags} libmyjit.a

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/include/myjit \
        $RPM_BUILD_ROOT%{l_prefix}/lib
    %{l_shtool} install -c -m 644 \
        libmyjit.a $RPM_BUILD_ROOT%{l_prefix}/lib/
    %{l_shtool} install -c -m 644 \
        myjit/*.h $RPM_BUILD_ROOT%{l_prefix}/include/myjit/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

