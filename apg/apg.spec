##
##  apg.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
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
Name:         apg
Summary:      Automated Password Generator
URL:          http://www.adel.nursat.kz/apg/
Vendor:       Adel I. Mirzazhanov
Packager:     The OpenPKG Project
Distribution: OpenPKG [PLUS]
Group:        System
License:      GPL
Version:      2.1.0
Release:      20030611

#   list of sources
Source0:      http://www.adel.nursat.kz/apg/download/apg-%{version}.tar.gz
Patch0:       apg.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, gcc
PreReq:       OpenPKG, openpkg >= 20020206
AutoReq:      no
AutoReqProv:  no

%description
    Automated Password Generator is a set of tools for random
    password generation including a standalone password generator,
    an RFC972 password generation server, and a Perl client for the
    password generation server. These feature a built-in X9.17 random
    number generator, and 27 modes of password generation, including
    pronounceable password generation.

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst -s -e 's/^#.*include.*syslog\.h.*$//' apg.c
    %{l_shtool} subst -s -e 's/syslog.*LOG_.*;\(.*\)$/;\1/' apg.c errors.c
    %{l_shtool} subst -s -e 's/openlog.*;\(.*\)$/;\1/' apg.c
    %{l_shtool} subst -s -e 's/closelog.*;\(.*\)$/;\1/' apg.c

%build
    libs=""
    defs=""
    case "%{l_target}" in
        *-freebsd*    ) libs=""               ;;
        *-linux*      ) libs="-lnsl"          ;;
        *-solaris2.6* ) libs="-lnsl -lsocket" ; defs="-DNEED_SOCKLEN_T" ;;
        *-solaris*    ) libs="-lnsl -lsocket" ;;
        *-irix*       ) libs="-lnsl -lsocket" ; defs="-DNEED_SOCKLEN_T";;
    esac
    %{l_make} %{l_mflags -O} \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O} $defs" \
        CS_LIBS="$libs"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/sbin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man8
    %{l_shtool} install -c -s -m 755 \
        apg apgbfm $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -s -m 755 \
        apgd $RPM_BUILD_ROOT%{l_prefix}/sbin/
    %{l_shtool} install -c -m 644 \
        doc/man/apg.1 doc/man/apgbfm.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} install -c -m 644 \
        doc/man/apgd.8 $RPM_BUILD_ROOT%{l_prefix}/man/man8/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

