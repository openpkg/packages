##
##  xmlstarlet.spec -- OpenPKG RPM Specification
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
Name:         xmlstarlet
Summary:      XML Command Line Toolkit
URL:          http://xmlstar.sourceforge.net/
Vendor:       Mikhail Grushinskiy
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        SGML
License:      GPL
Version:      1.0.1
Release:      20050316

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/sourceforge/xmlstar/xmlstarlet-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  libxml, libxslt, libiconv, gcrypt, gpg-error
PreReq:       libxml, libxslt, libiconv, gcrypt, gpg-error
AutoReq:      no
AutoReqProv:  no

%description
    XMLStarlet is a set of command line utilities which can be used
    to transform, query, validate, and edit XML documents and files
    using simple set of shell commands in similar way it is done for
    plain text files using UNIX grep, sed, awk, diff, patch, join, etc
    commands.

%track
    prog xmlstarlet = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/xmlstar/
        regex     = xmlstarlet-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    export CC="%{l_cc} %{l_cppflags}"
    export CFLAGS="%{l_cflags -O} %{l_cppflags}"
    export CPPFLAGS="%{l_cppflags}"
    export LDFLAGS="%{l_ldflags}"
    export LIBS="-liconv -lgcrypt -lgpg-error"
    case "%{l_platform -t}" in
        *-sunos* ) LIBS="$LIBS -lsocket -lnsl" ;;
    esac
    ./configure \
        --prefix=%{l_prefix} \
        --with-libxml-prefix=%{l_prefix} \
        --with-libxslt-prefix=%{l_prefix} \
        --with-libiconv-dir=%{l_prefix}
    %{l_shtool} subst -e 's;-lpthread;;g' -e 's;-ldl;;g' src/Makefile
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/cat1
    %{l_shtool} install -c -s -m 755 \
        src/xml $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        doc/xmlstarlet.txt $RPM_BUILD_ROOT%{l_prefix}/man/cat1/xml.1
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

