##
##  html2text.spec -- OpenPKG RPM Specification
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
Name:         html2text
Summary:      Advanced HTML to text document converter
URL:          http://userpage.fu-berlin.de/~mbayer/tools/html2text.html
Vendor:       Arno Unkrig
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        Converter
License:      GPL
Version:      1.3.2a
Release:      20040207

#   list of sources
Source0:      ftp://ftp.ibiblio.org/pub/linux/apps/www/converters/html2text-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, gzip
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    A command line utility written in C++, html2text converts HTML
    documents (HTML 3.2) into plain text (ISO 8859-1). Each HTML document
    is loaded from a location indicated by an URI or read from standard
    input, and formatted into a stream of plain text characters that is
    written to standard output or into an output-file. The input-URI may
    specify a remote site, from that the documents are loaded with the
    Hypertext Transfer Protocol (HTTP).

%track
    prog html2text = {
        version   = %{version}
        url       = ftp://ftp.ibiblio.org/pub/linux/apps/www/converters/
        regex     = html2text-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    #   make configure use CXX from environment
    %{l_shtool} subst \
        -e 's;CXX=unknown;CXX=${CXX-unknown};' \
        -e 's;\("CC"\);"${CXX}" \1;' \
        configure
    #   avoid warning about antiquated C++ headers
    %{l_shtool} subst \
        -e 's;^\(CXXFLAGS *= *\);\1%{l_cxxflags} -Wno-deprecated ;' \
        Makefile.in
    #   simulate deprecated strstream.h
    %{l_shtool} subst \
        -e 's;<strstream.h>;<strstream>;' \
        -e 's;ostrstream;std::ostrstream;g' \
        format.C

%build
    CXX="%{l_cxx}" \
    ./configure
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_prefix}/bin/gunzip html2text.1.gz html2textrc.5.gz
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man5
    %{l_shtool} install -c -m 755 \
        html2text $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        html2text.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} install -c -m 644 \
        html2textrc.5 $RPM_BUILD_ROOT%{l_prefix}/man/man5/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

