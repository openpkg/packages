##
##  dparser.spec -- OpenPKG RPM Specification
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
Name:         dparser
Summary:      Scannerless GLR Parser Generator
URL:          http://dparser.sourceforge.net/
Vendor:       John Plevyak
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Language
License:      BSD
Version:      1.13
Release:      20050217

#   list of sources
Source0:      http://osdn.dl.sourceforge.net/dparser/d-%{version}-src.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    DParser is an simple but powerful tool for parsing. You can specify
    the form of the text to be parsed using a combination of regular
    expressions and grammar productions. Because of the parsing
    technique (technically a scannerless GLR parser based on the Tomita
    algorithm) there are no restrictions. The grammar can be ambiguous,
    right or left recursive, have any number of null productions, and
    because there is no separate tokenizer, can include whitespace in
    terminals and have terminals which are prefixes of other terminals.
    DParser handles not just well formed computer languages and data
    files, but just about any wacky situation that occurs in the real
    world.

%track
    prog dparser = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/dparser/
        regex     = d-(__VER__)-src\.tar\.gz
    }

%prep
    %setup -q -n d

%build
    %{l_make} %{l_mflags} \
        CC="%{l_cc}"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/include/dparser \
        $RPM_BUILD_ROOT%{l_prefix}/lib \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/share/dparser
    %{l_shtool} install -c -s -m 755 \
        make_dparser $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        dparse.h dparse_tables.h dsymtab.h \
        $RPM_BUILD_ROOT%{l_prefix}/include/dparser/
    %{l_shtool} install -c -m 644 \
        libdparse.a $RPM_BUILD_ROOT%{l_prefix}/lib/
    %{l_shtool} install -c -m 644 \
        make_dparser.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} install -c -m 644 \
        sample.g sample_parser.c manual.html \
        $RPM_BUILD_ROOT%{l_prefix}/share/dparser/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

