##
##  jam.spec -- OpenPKG RPM Package Specification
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
%define       V_perforce  2.5
%define       V_boost     2.0-m12
%define       V_freetype  2.5.3rc2

#   package information
Name:         jam
Summary:      Perforce Jam
URL:          http://www.perforce.com/jam/jam.html
Vendor:       Perforce Software, Inc.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Building
License:      Freely distributable
Version:      %{V_perforce}
Release:      20071114

#   list of sources
Source0:      ftp://ftp.perforce.com/pub/jam/jam-%{V_perforce}.tar
Source1:      http://switch.dl.sourceforge.net/boost/boost-build-%{V_boost}.tar.bz2
Source2:      http://david.freetype.org/jam/ftjam-%{V_freetype}.tar.bz2
Patch0:       jam.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, bison, gcc
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    Jam is a software build tool that makes building simple things
    simple and building complicated things manageable. Jam is a very
    good solution for conventional C/C++ compile-and-link builds.
    Because Jam understands C/C++ dependencies, there is no need to
    declare header or object files. The built-in Jam rule "Main" handles
    header file dependencies and object files both automatically and
    on-the-fly.

    This OpenPKG package contains both the original Jam from Perforce
    (jam), the enhanced Jam from the Boost Build system (bjam) and the
    enhanced Jam from the FreeType project (ftjam).

%track
    prog jam:jam = {
        version   = %{V_perforce}
        url       = ftp://ftp.perforce.com/pub/jam/
        regex     = jam-(__VER__)\.tar
    }
    prog jam:bjam = {
        version   = %{V_boost}
        url       = http://www.boost.org/tools/build/v2/index.html
        regex     = boost-build-(__VER__)\.tar\.bz2
    }
    prog jam:ftjam = {
        version   = %{V_freetype}
        url       = http://david.freetype.org/jam/
        regex     = ftjam-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %patch -p0

%build
    ( cd jam-%{V_perforce}
      %{l_shtool} subst \
          -e 's;^\(CC[ 	]*=\).*$;\1 %{l_cc};' \
          -e 's;^\(CFLAGS[ 	]*=\).*$;\1 %{l_cflags} -O0;' \
          Makefile
      %{l_make} %{l_mflags}
    ) || exit $?
    ( cd boost-build/jam_src
      sh ./build.sh
    ) || exit $?
    ( cd ftjam-%{V_freetype}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      ./configure \
          --prefix=%{l_prefix}
      %{l_make} %{l_mflags}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/share/jam/bjam
    %{l_shtool} install -c -s -m 755 \
        jam-%{V_perforce}/bin.*/jam $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        boost-build/jam_src/bin.*/bjam $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        ftjam-%{V_freetype}/bin.unix/jam $RPM_BUILD_ROOT%{l_prefix}/bin/ftjam
    %{l_shtool} install -c -m 644 \
        boost-build/doc/html/jam/*.html $RPM_BUILD_ROOT%{l_prefix}/share/jam/bjam/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%doc %{l_prefix}/share/jam/bjam/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

