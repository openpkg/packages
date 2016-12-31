##
##  nanomsg.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         nanomsg
Summary:      Network Communication Library
URL:          http://nanomsg.org/
Vendor:       Martin Sustrik
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Networking
License:      MIT
Version:      0.8
Release:      20160320

#   list of sources
Source0:      https://github.com/nanomsg/nanomsg/releases/download/%{version}-beta/nanomsg-%{version}-beta.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101

%description
    nanomsg is a socket library that provides several common
    communication patterns. It aims to make the networking layer
    fast, scalable, and easy to use. Implemented in C, it works on a
    wide range of operating systems with no further dependencies. The
    communication patterns, also called "scalability protocols", are
    basic blocks for building distributed systems. By combining them you
    can create a vast array of distributed applications. The following
    scalability protocols are currently available: PAIR - simple
    one-to-one communication; BUS - simple many-to-many communication;
    REQREP - allows to build clusters of stateless services to process
    user requests; PUBSUB - distributes messages to large sets of
    interested subscribers; PIPELINE - aggregates messages from multiple
    sources and load balances them among many destinations; SURVEY -
    allows to query state of multiple applications in a single go.

%track
    prog nanomsg = {
        version   = %{version}
        url       = https://github.com/nanomsg/nanomsg/releases
        regex     = nanomsg-(__VER__)-beta\.tar\.gz
    }

%prep
    %setup -q -n nanomsg-%{version}-beta

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --enable-nanocat \
        --disable-debug \
        --disable-doc \
        --disable-shared
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

