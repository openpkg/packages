##
##  makepp.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_main 1.50
%define       V_cvs  070728

#   package information
Name:         makepp
Summary:      Make Plus Plus
URL:          http://makepp.sourceforge.net/
Vendor:       G. Holt, A. Johnson, D. Peiffer
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Building
License:      GPL/Artistic
Version:      %{V_main}.%{V_cvs}
Release:      20070729

#   list of sources
Source0:      http://www.cpan.org/authors/id/P/PF/PFEIFFER/makepp-%{V_main}-cvs-%{V_cvs}.tgz
Patch0:       makepp.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, perl
PreReq:       OpenPKG, openpkg >= 20060823, perl, perl-crypto
AutoReq:      no
AutoReqProv:  no

%description
    Makepp is a drop-in replacement for GNU make which has a number
    of features that allow for more reliable builds and simpler build
    files. It supports almost all of the syntax that GNU make supports,
    and can be used with makefiles produced by utilities such as
    automake. It is called makepp (or make++) because it was designed
    for building C++ programs. Also its relationship to make is supposed
    to be analogous to C++'s relationship to C: it is almost 100%
    backward compatible but adds a number of new features.

%track
    prog makepp = {
        version   = %{V_main}-cvs-%{V_cvs}
        url       = http://www.cpan.org/authors/id/P/PF/PFEIFFER/
        regex     = makepp-(\d+\.\d+(?:\.\d+)?(?:-cvs-(\d+))?)\.tgz
    }

%prep
    %setup -q -c
    %patch -p0

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/share/makepp/html \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} subst \
        -e 's;/usr/local;%{l_prefix};g' \
        cvs/install.pl
    ( cd cvs
      export DESTDIR="$RPM_BUILD_ROOT"
      %{l_prefix}/bin/perl install.pl
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

