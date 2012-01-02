##
##  libeio.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2012 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         libeio
Summary:      Event-based Asynchronous I/O Library
URL:          http://software.schmorp.de/pkg/libeio.html
Vendor:       Marc Lehmann
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        System
License:      GPL
Version:      20100812
Release:      20100812

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/libeio/libeio-%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, automake, autoconf, libtool
PreReq:       OpenPKG, openpkg >= 20100101

%description
    Libeio is a full-featured asynchronous I/O library for C, modelled
    in similar style and spirit as libev. Features include: asynchronous
    read, write, open, close, stat, unlink, fdatasync, mknod, readdir
    etc. (basically the full POSIX API). sendfile (native on solaris,
    linux, hp-ux, freebsd, emulated everywehere else), readahead
    (emulated where not available).

%track
    prog libeio = {
        version   = %{version}
        url       = http://download.openpkg.org/components/versioned/libeio/
        regex     = libeio-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n libeio

%build
    ./autogen.sh
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

