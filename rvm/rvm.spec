##
##  rvm.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2009 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         rvm
Summary:      RSYNC Vault Manager
URL:          http://rvm.sourceforge.net/
Vendor:       Michael Peek
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Filesystem
License:      GPL
Version:      1.03
Release:      20080704

#   list of sources
Source0:      http://switch.dl.sourceforge.net/rvm/rvm_%{version}.tar.gz
Patch0:       rvm.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823, rsync, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20060823, rsync
AutoReq:      no
AutoReqProv:  no

%description
    RVM is an archive manager that uses RSYNC to manage backups of
    multiple clients across multiple logical partitions (vaults). It
    has some features that some other RSYNC-based backup schemes lack,
    such as being written in C++, needing no scripts or other programs
    than rsync(1) and any binaries on which rsync(1) depends (such
    as ssh(1)), the ability to manage multiple instances of RSYNC
    connections to separate clients in parallel, the ability to use
    multiple logical partitions (vaults) in a configurable fashion for
    purporses of redundancy and added reliability, and the use of hard
    links for files that have not changed from one archive to the next.

%track
    prog rvm = {
        version   = %{version}
        url       = http://sourceforge.net/projects/rvm/files/
        regex     = rvm[-_](__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O} -Wno-deprecated -Wno-write-strings" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --with-default-config-file=%{l_prefix}/etc/rvm/rvm.conf \
        --with-default-log-dir=%{l_prefix}/var/rvm/ \
        --with-rsync=%{l_prefix}/bin/rsync
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

