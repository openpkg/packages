##
##  doxygen.spec -- OpenPKG RPM Specification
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

#   package information
Name:         doxygen
Summary:      Source Code Documentation Extraction Tool
URL:          http://www.stack.nl/~dimitri/doxygen/
Vendor:       Dimitri van Heesch
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Text
License:      GPL
Version:      1.4.1
Release:      20050107

#   list of sources
Source0:      ftp://ftp.stack.nl/pub/users/dimitri/doxygen-%{version}.src.tar.gz
Patch0:       doxygen.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, flex, bison, perl, gcc
PreReq:       OpenPKG, openpkg >= 20040130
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

    #   avoid optimization on some sources, it tends to eat all
    #   available memory
    %{l_shtool} subst \
        -e '/config.cpp/s/\$(CXXFLAGS)/-DENGLISH_ONLY -Wall -W/' \
        src/Makefile.libdoxycfg

    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        INSTALL=$RPM_BUILD_ROOT%{l_prefix} \
        INSTTOOL="%{l_shtool} install"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

