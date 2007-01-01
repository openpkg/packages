##
##  noweb.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         noweb
Summary:      Literate Programming Tool
URL:          http://www.eecs.harvard.edu/~nr/noweb/
Vendor:       Norman Ramsey
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Typesetting
License:      GPL
Version:      2.11b
Release:      20061013

#   list of sources
Source0:      ftp://ftp.eecs.harvard.edu/pub/nr/noweb-%{version}.tgz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, icon
PreReq:       OpenPKG, openpkg >= 20040130, icon
AutoReq:      no
AutoReqProv:  no

%description
    Literate programming is the art of preparing programs for human
    readers. Noweb is designed to meet the needs of literate programmers
    while remaining as simple as possible. Its primary advantages are
    simplicity, extensibility, and language-independence. noweb uses 5
    control sequences to WEB's 27. The noweb manual is only 3 pages; an
    additional page explains how to customize its LaTeX output. Noweb
    works ``out of the box'' with any programming language, and supports
    TeX, LaTeX, HTML, and troff back ends.

%track
    prog noweb = {
        comment   = "rse: 2.11 missed some bootstrap files and hence would require an already installed noweb"
        version   = %{version}
        url       = ftp://ftp.eecs.harvard.edu/pub/nr/
        regex     = noweb-(__VER__)\.tgz
    }

%prep
    %setup -q

%build
    cd src
    %{l_make} %{l_mflags} \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}" \
        LIBSRC=icon \
        ICONC=icont \
        BIN=%{l_prefix}/bin \
        MAN=%{l_prefix}/man \
        LIB=%{l_prefix}/share/noweb \
        TEXINPUTS=%{l_prefix}/share/noweb/tex \
        ELISP=%{l_prefix}/share/noweb/elisp

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man \
        $RPM_BUILD_ROOT%{l_prefix}/share/noweb
    cd src
    %{l_make} %{l_mflags} install \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}" \
        LIBSRC=icon \
        ICONC=icont \
        BIN=$RPM_BUILD_ROOT%{l_prefix}/bin \
        MAN=$RPM_BUILD_ROOT%{l_prefix}/man \
        LIB=$RPM_BUILD_ROOT%{l_prefix}/share/noweb \
        TEXINPUTS=$RPM_BUILD_ROOT%{l_prefix}/share/noweb/tex \
        ELISP=$RPM_BUILD_ROOT%{l_prefix}/share/noweb/elisp
    cd ..
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/noweb/elisp
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    ( cd $RPM_BUILD_ROOT%{l_prefix}
      %{l_shtool} subst \
          -e "s;$RPM_BUILD_ROOT%{l_prefix}/share/noweb;%{l_prefix}/share/noweb;g" \
          bin/nodefs bin/noroff bin/noroots bin/notangle bin/nountangle \
          bin/noweave bin/noweb bin/nuweb2noweb share/noweb/pipedocs
    ) || exit $?
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

