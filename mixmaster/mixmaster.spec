##
##  mixmaster.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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

#   FIXME: rse: reasonable default configuration missing

#   package information
Name:         mixmaster
Summary:      Anonymous Remailer
URL:          http://mixmaster.sourceforge.net/
Vendor:       Lance Cottrell & Ulf Möller
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        JUNK
Group:        Mail
License:      GPL
Version:      3.0rc1
Release:      20070112

#   list of sources
Source0:      http://switch.dl.sourceforge.net/mixmaster/mixmaster-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  ncurses, zlib, pcre, openssl
PreReq:       ncurses, zlib, pcre, openssl
AutoReq:      no
AutoReqProv:  no

%description
    Mixmaster is an anonymous remailer. Remailers provide protection
    against traffic analysis and allow users to send email anonymously
    or pseudonymously. Mixmaster consists of both client and server
    installations.

%track
    prog mixmaster = {
        disabled
        comment   = "rse: JUNK class package"
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/mixmaster/
        regex     = mixmaster-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    cd Src
    cp Makefile.in Makefile
    %{l_shtool} subst \
        -e 's;\%INC;%{l_cppflags};' \
        -e 's;\%DEF;-DUSE_ZLIB -DUSE_PCRE -DUSE_NCURSES -DHAVE_NCURSES_H;' \
        -e 's;\%LDFLAGS;%{l_ldflags};' \
        -e 's;\%LIBS;-lpcre -lz -lcrypto -lssl -lncurses;' \
        -e 's;\%MIXDIR;-DSPOOL=\\"%{l_prefix}/var/mixmaster\\";' \
        -e 's;^\(CC =\).*;\1 %{l_cc};' \
        -e 's;^\(OPT =\).*;\1 %{l_cflags -O};' \
        Makefile
    %{l_make} %{l_mflags -O} mixmaster mpgp

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/mixmaster \
        $RPM_BUILD_ROOT%{l_prefix}/var/mixmaster
    %{l_shtool} install -c -s -m 755 \
        Src/mixmaster Src/mpgp $RPM_BUILD_ROOT%{l_prefix}/libexec/mixmaster/
    %{l_shtool} install -c -m 644 \
        conf/* $RPM_BUILD_ROOT%{l_prefix}/libexec/mixmaster/
    %{l_shtool} install -c -m 644 \
        mixmaster.1 mpgp.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(755,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/mixmaster'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

