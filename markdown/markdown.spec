##
##  markdown.spec -- OpenPKG RPM Package Specification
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
%define       V_base  0.4.12
%define       V_rev   22
%define       V_git   2a5daec

#   package information
Name:         markdown
Summary:      Markdown Processor
URL:          https://github.com/jgm/peg-markdown
Vendor:       John MacFarlane
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Typesetting
License:      MIT/GPL
Version:      %{V_base}
Release:      20111217

#   list of sources
Source0:      http://download.openpkg.org/components/versioned/markdown/jgm-peg-markdown-%{V_base}-%{V_rev}-g%{V_git}.tar.gz
Patch0:       markdown.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, peg, make, gcc, pkgconfig, w3m
PreReq:       OpenPKG, openpkg >= 20100101
BuildPreReq:  glib2
PreReq:       glib2

%description
    This is an implementation of John Gruber's markdown in C. It uses a
    parsing expression grammar (PEG) to define the syntax. This should
    allow easy modification and extension. It currently supports output
    in HTML, LaTeX, ODF, or groff_mm formats, and adding new formats is
    relatively easy.

%track
    prog markdown = {
        version   = %{V_base}-%{V_rev}-g%{V_git}
        url       = http://download.openpkg.org/components/versioned/markdown/
        regex     = jgm-peg-markdown-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n jgm-peg-markdown-%{V_git}
    %patch -p0

%build
    %{l_make} %{l_mflags} \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}" \
        LDFLAGS="%{l_ldflags}" \
        LEG="%{l_prefix}/bin/leg"
    ./markdown README.markdown >README.html
    HOME=`pwd` %{l_prefix}/bin/w3m -dump README.html >markdown.1

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/cat1
    %{l_shtool} install -c -s -m 755 \
        markdown $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        markdown.1 $RPM_BUILD_ROOT%{l_prefix}/man/cat1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

