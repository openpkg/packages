##
##  tla.spec -- OpenPKG RPM Specification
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
Name:         tla
Summary:      Tom Lord's Arch revision control system
URL:          http://www.gnu.org/software/gnu-arch/
Vendor:       Tom Lord
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        SCM
License:      GPL
Version:      1.3
Release:      20050207

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/gnu-arch/tla-%{version}.tar.gz
Patch0:       tla.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, diffutils, patch, make, gcc, grep
PreReq:       OpenPKG, openpkg >= 20040130, diffutils, patch
AutoReq:      no
AutoReqProv:  no

%description
    Tom Lord's Arch (tla) is an implementation of the Arch revision
    control system. Arch is a really nifty revision control system.
    It's "whole-tree changeset based" which means, roughly, that it
    can handle (with atomic commits) file and directory adds, deletes,
    and renames cleanly, and that it does branching simply and easily.
    Arch is also "distributed" which means, for example that you can
    make arch branches of your own from remote projects, even if you
    don't have write access to the revision control archives for those
    projects.

%track
    prog tla = {
        version   = %{version}
        url       = ftp://ftp.gnu.org/gnu/gnu-arch/
        regex     = tla-(\d+\.\d+(\.\d+)*)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    ( cd src/
      mkdir \=build
      cd \=build/
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      ../configure \
          --prefix=%{l_prefix} \
          --with-gnu-diff=%{l_prefix}/bin/diff \
          --with-gnu-diff3=%{l_prefix}/bin/diff3 \
          --with-gnu-patch=%{l_prefix}/bin/patch
      %{l_make} %{l_mflags}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    ( cd src/\=build/
      %{l_shtool} subst -s \
          -e "s;\$(destdir);$RPM_BUILD_ROOT;g" \
          ../build-tools/Makefiles/rules.mk
      %{l_make} %{l_mflags} install
    ) || exit $?
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

