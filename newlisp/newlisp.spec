##
##  newlisp.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2009 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         newlisp
Summary:      LISP Interpreter
URL:          http://www.newlisp.org/
Vendor:       Lutz Mueller
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      GPL
Version:      10.1.7
Release:      20091126

#   list of sources
Source0:      http://newlisp.nfshost.com/downloads/newlisp-%{version}.tgz
Patch0:       newlisp.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, gcc
PreReq:       OpenPKG, openpkg >= 20060823
AutoReq:      no
AutoReqProv:  no

%description
    newLISP is a Lisp-like, general-purpose scripting language. It has
    all the magic of traditional LISP but is easier to learn and use.
    newLISP is friendly, fast, and small. Most of the functions you will
    ever need are already built in.

%track
    prog newlisp = {
        version   = %{version}
        url       = http://newlisp.nfshost.com/downloads/
        regex     = newlisp-(__VER__)\.tgz
    }

%prep
    %setup -q
    %patch -p0

%build
    ./configure
    case "%{l_platform -t}" in
        amd64-*bsd*    ) makefile="makefile_bsdLP64"   ;;
        sparc64-*bsd*  ) makefile="makefile_bsdLP64"   ;;
        *-*bsd*        ) makefile="makefile_bsd"       ;;
        amd64-linux*   ) makefile="makefile_linuxLP64" ;;
        sparc64-linux* ) makefile="makefile_linuxLP64" ;;
        *-linux*       ) makefile="makefile_linux"     ;;
        amd64-sunos*   ) makefile="makefile_sunosLP64" ;;
        sparc64-sunos* ) makefile="makefile_sunosLP64" ;;
        *-sunos*       ) makefile="makefile_sunos"     ;;
        *              ) makefile="makefile"           ;;
    esac
    %{l_make} %{l_mflags} -f $makefile

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man \
        $RPM_BUILD_ROOT%{l_prefix}/share/newlisp
    %{l_make} %{l_mflags} install \
        bindir=$RPM_BUILD_ROOT%{l_prefix}/bin \
        mandir=$RPM_BUILD_ROOT%{l_prefix}/man \
        datadir=$RPM_BUILD_ROOT%{l_prefix}/share/newlisp \
        GUISERVER=$RPM_BUILD_ROOT%{l_prefix}/share/newlisp
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

