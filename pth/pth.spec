##
##  pth.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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
Name:         pth
Summary:      GNU Portable Threads
URL:          http://www.gnu.org/software/pth/
Vendor:       Ralf S. Engelschall
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        System
License:      GPL
Version:      2.0.1
Release:      20040713

#   package options
%option       with_optimize no
%option       with_pthread  no

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/pth/pth-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    Pth is a very portable POSIX/ANSI-C based library for Unix platforms
    which provides non-preemptive priority-based scheduling for multiple
    threads of execution (aka `multithreading') inside event-driven
    applications. All threads run in the same address space of the
    application process, but each thread has its own individual program
    counter, run-time stack, signal mask and errno variable.

%track
    prog pth = {
        version   = %{version}
        url       = ftp://ftp.gnu.org/gnu/pth/
        regex     = pth-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    touch config.cache
    case "%{l_platform -t}" in
        alpha-freebsd5.[01] )
            #   FIXME: FreeBSD 5.0/5.1 makecontext(3) is broken on Alpha
            ( echo "ac_cv_func_makecontext=no"
              echo "ac_cv_func_getcontext=no"
              echo "ac_cv_func_setcontext=no"
              echo "ac_cv_func_swapcontext=no"
              echo "ac_cv_stacksetup_makecontext=no"
              echo "ac_cv_check_mcsc=no"
            ) >config.cache
            ;;
    esac
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --cache-file=./config.cache \
        --prefix=%{l_prefix} \
        --includedir="%{l_prefix}/include/pth" \
        --libdir="%{l_prefix}/lib/pth" \
%if "%{with_pthread}" == "yes"
        --enable-pthread \
%endif
        --disable-tests \
        --enable-batch \
        --enable-syscall-soft \
%if "%{with_optimize}" == "yes"
        --enable-optimize \
%endif
        --disable-shared
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%not %dir %{l_prefix}/share/aclocal'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

