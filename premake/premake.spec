##
##  premake.spec -- OpenPKG RPM Package Specification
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
Name:         premake
Summary:      Build-Specification Generator
URL:          http://industriousone.com/premake
Vendor:       Jason Perkins
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Building
License:      GPL
Version:      4.1.2
Release:      20100106

#   list of sources
Source0:      http://switch.dl.sourceforge.net/premake/premake-%{version}-src.zip
Patch0:       premake.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, infozip, make
PreReq:       OpenPKG, openpkg >= 20060823
AutoReq:      no
AutoReqProv:  no

%description
    Premake is a build configuration tool. Describe your build using a
    simple, easy to read syntax and let Premake generate the project
    files for your specific toolset. Premake makes it easy to manage
    your builds, on one platform or many, and the full-featured Lua
    scripting engine makes build configuration tasks a breeze.

%track
    prog premake = {
        version   = %{version}
        url       = http://industriousone.com/premake/download
        regex     = premake-(\d+\.\d+(?:\.\d+)?)-src\.zip
    }

%prep
    %setup -q -T -c
    ( cd .. && unzip -q -x %{SOURCE0} ) || exit $?
    %patch -p0

%build
    cd build/gmake.unix
    ldflags="-lm"
    case "%{l_platform -t}" in
        *-linux* ) ldflags="$ldflags -ldl" ;;
    esac
    %{l_make} %{l_mflags} \
        CC="%{l_cc}" \
        LDFLAGS="$ldflags"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -s -m 755 \
        bin/release/premake4 $RPM_BUILD_ROOT%{l_prefix}/bin/premake
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

