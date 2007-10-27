##
##  doxygen.spec -- OpenPKG RPM Package Specification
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
Name:         doxygen
Summary:      Source Code Documentation Extraction Tool
URL:          http://www.doxygen.org/
Vendor:       Dimitri van Heesch
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Development
License:      GPL
Version:      1.5.4
Release:      20071027

#   list of sources
Source0:      ftp://ftp.stack.nl/pub/users/dimitri/doxygen-%{version}.src.tar.gz
Patch0:       doxygen.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, flex, bison, perl, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  libiconv
PreReq:       libiconv
AutoReq:      no
AutoReqProv:  no

%description
    Doxygen is a documentation system for C, C++, Java, and IDL.

%track
    prog doxygen = {
        version   = %{version}
        url       = ftp://ftp.stack.nl/pub/users/dimitri/
        regex     = doxygen-(\d+\.\d+(\.\d+)?)\.src\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    opt=""
    case "%{l_platform -t}" in
        *-freebsd* ) opt="--platform freebsd-g++" ;;
        *-linux*   ) opt="--platform linux-g++"   ;;
        *-sunos*   ) opt="--platform solaris-g++" ;;
    esac
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    %{l_bash} ./configure \
        --prefix %{l_prefix} \
        --perl %{l_prefix}/bin/perl \
        --make %{l_prefix}/bin/make \
        --install %{l_prefix}/bin/install \
        --release \
        --english-only \
        $opt
    ( cd src
      %{l_make} %{l_mflags} Makefile.libdoxycfg Makefile.doxygen
    ) || exit $?
    %{l_shtool} subst \
        -e 's;\(INCPATH[ 	]=.*\)$;\1 %{l_cppflags};' \
        src/Makefile.libdoxycfg
    %{l_shtool} subst \
        -e 's;\(LIBS[ 	]=.*\)$;\1 %{l_ldflags} -liconv;' \
        src/Makefile.doxygen
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        INSTALL=$RPM_BUILD_ROOT%{l_prefix} \
        INSTTOOL="%{l_shtool} install" || true
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

