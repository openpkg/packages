##
##  ghc.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
%define       V_boot   6.2.2
%define       V_major  6.4
%define       V_minor  20050308

#   package information
Name:         ghc
Summary:      Glasgow Haskell Compiler
URL:          http://haskell.org/ghc/
Vendor:       University of Glasgow
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Language
License:      X11-style
Version:      %{V_major}.%{V_minor}
Release:      20050309

#   list of sources
Source0:      http://haskell.org/ghc/dist/stable/dist/ghc-%{version}-src.tar.bz2
Source1:      http://haskell.org/ghc/dist/%{V_boot}/FreeBSD/ghc-%{V_boot}-i386-unknown-freebsd-boot.tar.bz2
Source2:      http://haskell.org/ghc/dist/%{V_boot}/ghc-%{V_boot}-i386-linux-glibc2.2.tar.bz2
Source3:      http://haskell.org/ghc/dist/%{V_boot}/ghc-%{V_boot}-sparc-sun-solaris2.tar.bz2
Patch0:       ghc.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, perl, make
PreReq:       OpenPKG, openpkg >= 20040130, gcc
AutoReq:      no
AutoReqProv:  no

%description
    GHC is a state-of-the-art, open source, compiler and interactive
    environment for the functional language Haskell. GHC supports the
    entire Haskell 98 language plus a wide variety of extensions.
    GHC compiles Haskell code either by using an intermediate C
    compiler (GCC), or by generating native code on some platforms.
    The interactive environment compiles Haskell to bytecode, and
    supports execution of mixed bytecode/compiled programs. Profiling
    is supported, both by time/allocation and various kinds of heap
    profiling. GHC comes with a wide range of libraries.

%track
    prog ghc = {
        version   = %{version}
        url       = http://haskell.org/ghc/dist/stable/dist/
        regex     = ghc-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q
    %patch -p0

    #   optionally unpack bootstrapping distribution
    if [ ! -f %{l_prefix}/bin/ghc ]; then
        case "%{l_platform -t}" in
            i?86-freebsd* ) boot="%{SOURCE1}" ;;
            i?86-linux*   ) boot="%{SOURCE2}" ;;
            sun*-sunos*   ) boot="%{SOURCE3}" ;;
            * ) echo "platform \"%{l_platform -t}\" not supported"; exit 1 ;;
        esac
        %{l_bzip2} -d -c $boot | %{l_tar} xf -
    fi

%build
    #   determine bootstrapping installation
    if [ -f %{l_prefix}/bin/ghc ]; then
        #   use version from previous package release
        #   and perform a stage 1 build only
        l_ghc=%{l_prefix}/bin/ghc
        m_target="stage1 stage=1"
    else
        #   use the pre-built bootstrap distribution in-place
        #   and perform a full-featured stage 1 and stage 2 build
        ( cd ghc-%{V_boot}-boot
          ./configure
          %{l_make} %{l_mflags} in-place
        ) || exit $?
        l_ghc="`pwd`/`echo ghc-%{V_boot}-boot/bin/*`/ghc-%{V_boot}"
        m_target="bootstrap"
    fi

    #   configure program
    ( echo "GhcLibWays="
    ) >>mk/build.mk
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-ghc="${l_ghc}" \
        --with-gcc="%{l_cc}"

    #   workaround build-time ~/.ghc/ storage
    export HOME=`pwd`

    #   build program
    %{l_make} %{l_mflags} $m_target

%install
    #   install program
    rm -rf $RPM_BUILD_ROOT
    if [ -f %{l_prefix}/bin/ghc ]; then
        #   install the stage 1
        m_target="install stage=1"
    else
        #   install the stage 2
        m_target="install"
    fi
    %{l_make} %{l_mflags} $m_target \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix}

    #   adjust and strip down installation
    for prog in ghc ghc-pkg ghci; do
        rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/$prog
        mv  $RPM_BUILD_ROOT%{l_prefix}/bin/$prog-%{version} \
            $RPM_BUILD_ROOT%{l_prefix}/bin/$prog
    done
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

