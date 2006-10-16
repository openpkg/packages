##
##  ruli.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2006 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2006 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         ruli
Summary:      Resolver User Layer Interface
URL:          http://www.nongnu.org/ruli/
Vendor:       Everton da Silva Marques
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        DNS
License:      GPL
Version:      0.36
Release:      20061016

#   list of sources
Source0:      http://download.savannah.nongnu.org/releases/ruli/ruli_%{version}.orig.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  liboop
PreReq:       liboop
AutoReq:      no
AutoReqProv:  no

%description
    RULI stands for Resolver User Layer Interface. It is a C library
    built on top of an asynchronous DNS stub resolver. RULI provides an
    easy-to-use interface for querying DNS SRV resource records. The
    goal is to promote wide deployment of SRV-cognizant software. RULI
    aims to fully support SRV-related standards. As side-effect, RULI
    also provides a general-purpose, event-driven, asynchronous, stub
    DNS resolver.

%track
    prog ruli = {
        version   = %{version}
        url       = http://download.savannah.nongnu.org/releases/ruli/
        regex     = ruli_(__VER__)(\.orig)?\.tar\.gz
    }

%prep
    %setup -q

%build
    ( cd src
      %{l_make} %{l_mflags -O} \
          CC="%{l_cc}" \
          OOP_BASE_DIR="%{l_prefix}" \
          libruli.a
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/include/ruli \
        $RPM_BUILD_ROOT%{l_prefix}/lib \
        $RPM_BUILD_ROOT%{l_prefix}/man/man3
    %{l_shtool} install -c -m 644 \
        src/*.h $RPM_BUILD_ROOT%{l_prefix}/include/ruli/
    %{l_shtool} install -c -m 644 \
        src/libruli.a $RPM_BUILD_ROOT%{l_prefix}/lib/
    %{l_shtool} install -c -m 644 \
        doc/man/*.3 $RPM_BUILD_ROOT%{l_prefix}/man/man3/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

