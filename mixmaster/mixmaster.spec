##
##  mixmaster.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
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
Name:         mixmaster
Summary:      Anonymous Remailer
URL:          http://www.mixmaster.org/
Vendor:       John Doe
Packager:     The OpenPKG Project
Distribution: OpenPKG [EVAL]
Group:        Mail
License:      GPL
Version:      2.9.0
Release:      20030131

#   list of sources
Source0:      ftp://mixmaster.anonymizer.com/pub/source/mixmaster-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030103, make, ncurses, zlib, pcre, openssl
PreReq:       OpenPKG, openpkg >= 20030103
AutoReq:      no
AutoReqProv:  no

%description
    Mixmaster is an anonymous remailer. Remailers provide protection
    against traffic analysis and allow users to send email anonymously
    or pseudonymously. Mixmaster consists of both client and server
    installations.

%prep
    %setup -q

%build
    ( cd Src;
      cp Makefile.in Makefile
      %{l_shtool} subst \
        -e 's;\%INC;-I%{l_prefix}/include;' \
        -e 's;\%DEF;-DUSE_ZLIB -DUSE_PCRE -DUSE_NCURSES -DHAVE_NCURSES_H;' \
        -e 's;\%LIBS;-lpcre -lz -lcrypto -lssl -lncurses;' \
        -e 's;\%LDFLAGS;-L%{l_prefix}/lib;' \
        -e 's;\%MIXDIR;-DSPOOL=\\"%{l_prefix}/var/mixmaster\\";' \
        Makefile

        %{l_make} %{l_mflags} \
            CC="%{l_cc}" \
            OPT="%{l_cflags -O}"
    )

%install
    rm -rf $RPM_BUILD_ROOT

    %{l_shtool} mkdir -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/mixmaster \
        $RPM_BUILD_ROOT%{l_prefix}/var/mixmaster
    %{l_shtool} install -c -s -m 755 \
        Src/mix $RPM_BUILD_ROOT%{l_prefix}/libexec/mixmaster/
    # FIXME mlelstv - installing two template files
    for f in conf/*; do
        %{l_shtool} install -c -m 644 \
            $f $RPM_BUILD_ROOT%{l_prefix}/libexec/mixmaster/
    done
    %{l_shtool} install -c -m 644 \
        mix.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%attr(755,%{l_rusr},%{l_rgrp}) %{l_prefix}/var/mixmaster'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

