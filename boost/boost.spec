##
##  boost.spec -- OpenPKG RPM Specification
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
%define       V_openpkg    1.32.0
%define       V_dist       1_32_0

#   package information
Name:         boost
Summary:      Peer Reviewed Portable C++ Libraries
URL:          http://www.boost.org/
Vendor:       Boost community
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Language
License:      Boost Software License
Version:      %{V_openpkg}
Release:      20050303

#   package options
%option       with_debug     yes
%option       with_optimize  yes
%option       with_threads   yes
%option       with_python    no

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/boost/boost_%{V_dist}.tar.bz2
Patch0:       boost.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc
PreReq:       OpenPKG, openpkg >= 20040130, gcc
%if "%{with_python}" == "yes"
BuildPreReq:  python
PreReq:       python
%endif
AutoReq:      no
AutoReqProv:  no

%description
    The boost collection provides peer reviewed portable C++ source
    libraries. The emphasis is on libraries which work well with the C++
    Standard Library. The libraries are intended to be widely useful, and
    are in regular use by thousands of programmers across a broad spectrum
    of applications.

%track
    prog boost = {
        version   = %{V_dist}
        url       = http://prdownloads.sourceforge.net/boost/
        regex     = boost_(__VER__)\.tar\.bz2
    }

%prep
    %setup -q -n boost_%{V_dist}

    #   acommodate platforms missing wide character support
    case "%{l_platform -t}" in
        *-freebsd* )
            %{l_shtool} subst \
                -e 's;.*<lib>boost_wserialization.*;;' \
                libs/serialization/build/Jamfile
            ;;
    esac

    #   acommodate python conditional stupid logic
%if "%{with_python}" == "yes"
%else
    %patch -p0
    rm -rf libs/python boost/python* tools/build/v1/python.jam
%endif

%build
    #   bootstrap bjam, the boost build system
    ( cd tools/build/jam_src
      ./build.sh gcc
    ) || exit $?

    #   create build subdirectory, prepare to build
    mkdir obj
    ln -s tools/build/jam_src/bin.*/bjam bjam

    #   build all libraries, maybe with python bindings
%if "%{with_debug}" == "yes"
    debugopts="debug release"
%else
    debugopts="release"
%endif
%if "%{with_optimize}" == "yes"
    optimizeopts="<optimization>speed <inlining>full"
%else
    optimizeopts="<optimization>off"
%endif
%if "%{with_threads}" == "yes"
    threadopts="<threading>single/multi"
%else
    threadopts="<threading>single"
%endif
%if "%{with_python}" == "yes"
    PYTHON_ROOT=%{l_prefix} PYTHON_VERSION= \
        ./bjam --builddir=obj -sBUILD="$debugopts $optimizeopts $threadopts -d2 <runtime-link>static" stage
%else
    ./bjam --builddir=obj -sBUILD="$debugopts $optimizeopts $threadopts -d2 <runtime-link>static" stage
%endif

%install
    rm -rf $RPM_BUILD_ROOT

    #   install headers and libs the bjam way
%if "%{with_debug}" == "yes"
    debugopts="debug release"
%else
    debugopts="release"
%endif
%if "%{with_optimize}" == "yes"
    optimizeopts="<optimization>speed <inlining>full"
%else
    optimizeopts="<optimization>off"
%endif
%if "%{with_threads}" == "yes"
    threadopts="<threading>single/multi"
%else
    threadopts="<threading>single"
%endif
%if "%{with_python}" == "yes"
    PYTHON_ROOT=%{l_prefix} PYTHON_VERSION= \
        ./bjam --prefix=$RPM_BUILD_ROOT%{l_prefix} -sBUILD="$debugopts $optimizeopts $threadopts -d2 <runtime-link>static" install
%else
    ./bjam --prefix=$RPM_BUILD_ROOT%{l_prefix} -sBUILD="$debugopts $optimizeopts $threadopts -d2 <runtime-link>static" install
%endif

    #   clean up stray version numbers, dynamic libs, and install bjam
    mv $RPM_BUILD_ROOT%{l_prefix}/include/boost-*/boost $RPM_BUILD_ROOT%{l_prefix}/include
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/include/boost-*
    find $RPM_BUILD_ROOT%{l_prefix}/lib/ \
        -name "*.so" -print -o \
        -name "libboost_*.so.%{V_openpkg}" \
        -print | xargs rm -f
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} install -c -m 755 \
        tools/build/jam_src/bin.*/bjam \
        $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

