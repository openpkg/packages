##
##  rspamd.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2011 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_opkg   0.3.7.1
%define       V_dist   0.3.7_1
%define       V_subdir 0.3.7_1

#   package information
Name:         rspamd
Summary:      Mail Anti-Spam Daemon
URL:          http://bitbucket.org/vstakhov/rspamd/
Vendor:       Vsevolod Stakhov
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Mail
License:      BSD
Version:      %{V_opkg}
Release:      20110227

#   list of sources
Source0:      http://bitbucket.org/vstakhov/rspamd/downloads/rspamd-%{V_dist}.tar.gz
Patch0:       rspamd.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, gcc, cmake, perl
PreReq:       OpenPKG, openpkg >= 20100101
BuildPreReq:  lua, pcre, glib2, gmime, libevent, libjudy
PreReq:       lua, pcre, glib2, gmime, libevent, libjudy

%description
    Rspamd is an anti-spam system designed to work faster than
    SpamAssassin by using event model and regular expression
    optimization. Currently released features: regexp rules for
    filtering different parts of messages; a number of built-in
    functions for analyzing messages; fuzzy hashes support; SURBL
    filters; email and character tables support; a control interface for
    remote managing and stats gathering; a Perl and Lua plugin system;
    statistics support (OSB/Winnow); compatibility with SpamAssassin;
    and a client program for email scanning. With similar rules, rspamd
    is about ten times faster than SpamAssassin.

%track
    prog rspamd = {
        version   = %{V_dist}
        url       = http://bitbucket.org/vstakhov/rspamd/downloads
        regex     = rspamd-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n rspamd-%{V_subdir}
    %patch -p0

%build
    %{l_shtool} subst \
        -e 's;parse_time;rspamd_parse_time;g' \
        src/*.[ch] src/plugins/*.[ch]
    cmake \
        -DCMAKE_BUILD_TYPE="Release" \
        -DCMAKE_INSTALL_PREFIX="%{l_prefix}" \
        -DCMAKE_C_COMPILER="%{l_cc}" \
        -DCMAKE_C_FLAGS="%{l_cflags} %{l_cppflags} -pthread" \
        -DCMAKE_EXE_LINKER_FLAGS="%{l_ldflags} -pthread" \
        -DENABLE_STATIC="ON" \
        -DUSE_GMIME24="ON" \
        -DRSPAMD_USER="%{l_rusr}" \
        -DRSPAMD_GROUP="%{l_rgrp}" \
        .
    %{l_make} %{l_mflags}

%install
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

