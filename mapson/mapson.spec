##
##  mapson.spec -- OpenPKG RPM Specification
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
Name:         mapson
Summary:      The mapSoN Spam Filter
URL:          http://mapson.sourceforge.net/
Vendor:       Peter Simons
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Mail
License:      GPL
Version:      3.0
Release:      20040705

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/sourceforge/mapson/mapson-%{version}.tar.gz
Source1:      setenv.h
Source2:      setenv.c
Source3:      unsetenv.h
Source4:      unsetenv.c
Patch0:       mapson.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, getopt, gcc, make
PreReq:       OpenPKG, openpkg >= 20040130, MTA
AutoReq:      no
AutoReqProv:  no

%description
    mapSoN is a simple but effective Spam filter for Unix, that is
    installed via the system's .forward mechanism. It prevents UCE by
    verifying the sender through a requested reply.

%track
    prog mapson = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/mapson/
        regex     = mapson-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    touch aclocal.m4
    mkdir libsetenv libunsetenv
    cp -f %{SOURCE setenv.c} libsetenv/
    cp -f %{SOURCE setenv.h} libsetenv/
    cp -f %{SOURCE unsetenv.c} libunsetenv/
    cp -f %{SOURCE unsetenv.h} libunsetenv/

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="-lgetopt" \
    ./configure \
        --prefix=%{l_prefix} \
        --sysconfdir=%{l_prefix}/etc/mapson \
        --with-mta=%{l_prefix}/sbin/sendmail
    %{l_make} %{l_mflags}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    rm -f $RPM_BUILD_ROOT%{l_prefix}/etc/mapson/*-sample
    rm -f $RPM_BUILD_ROOT%{l_prefix}/share/mapson/*-sample
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

