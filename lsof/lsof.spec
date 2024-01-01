##
##  lsof.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2024 OpenPKG Project <http://openpkg.org/>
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
Name:         lsof
Summary:      List Open Files
URL:          https://github.com/lsof-org/lsof
Vendor:       Victor A. Abell
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        BASE
Group:        Debugging
License:      BSD
Version:      4.93.2
Release:      20191226

#   list of sources
Source0:      https://github.com/lsof-org/lsof/archive/%{version}.tar.gz
Patch0:       lsof.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101, gcc
PreReq:       OpenPKG, openpkg >= 20160101

%description
    List Open Files (lsof) shows all currently open file descriptors of
    processes.

%track
    prog lsof = {
        version   = %{version}
        url       = https://github.com/lsof-org/lsof/releases
        regex     = (__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    export PATH="/bin:/usr/bin:$PATH"
    export LSOF_CC="%{l_cc}"
    export LSOF_MAKE="%{l_make} %{l_mflags}"
    case "%{l_platform -t}" in
        *-freebsd* ) platform="freebsd"; LSOF_CC="/usr/bin/cc"; LSOF_MAKE="/usr/bin/make" ;;
        *-linux*   ) platform="linux"   ;;
        *-sunos*   ) platform="solaris" ;;
        *-netbsd*  ) platform="netbsd"  ;;
        *-hpux*    ) platform="hpuxgcc" ;;
        *-aix*     ) platform="aixgcc" ;;
        * ) echo "Platform %{l_platform -t} not supported" 1>&2; exit 1 ;;
    esac
    ./Configure -n $platform
    eval $LSOF_MAKE

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man8
    %{l_shtool} install -c -s -m 755 \
        lsof $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        Lsof.8 $RPM_BUILD_ROOT%{l_prefix}/man/man8/lsof.8
    setgid=""
    case "%{l_platform -t}" in
        *-freebsd* ) setgid="kmem" ;;
        *-linux*   ) setgid="kmem" ;;
        *-sunos*   ) setgid="sys"  ;;
        *-netbsd*  ) setgid="kmem" ;;
        *-hpux*    ) setgid="sys"  ;;
        *-aix*     ) setgid="sys"  ;;
    esac
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        "%attr(2755,%{l_musr},$setgid) %{l_prefix}/bin/lsof"

%files -f files

%clean

