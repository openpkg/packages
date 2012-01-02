##
##  sass.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2012 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_dist 3.1.11
%define       V_rev  92
%define       V_git  4c3357a

#   package information
Name:         sass
Summary:      SASS Languages for CSS
URL:          http://sass-lang.com/
Vendor:       Hampton Catlin, Nathan Weizenbaum, Chris Eppstein
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      MIT
Version:      %{V_dist}.%{V_rev}
Release:      20111211

#   list of sources
Source0:      https://download.github.com/nex3-sass-%{V_dist}-%{V_rev}-g%{V_git}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101, ruby

%description
    SASS makes CSS fun again. It is an extension of CSS3, adding nested
    rules, variables, mixins, selector inheritance, and more. It's
    translated to well-formatted, standard CSS using the command line
    tool or a web-framework plugin.

%track
    prog sass = {
        version   = %{V_dist}
        url       = https://github.com/nex3/sass/downloads
        regex     = (\d+\.\d+\.\d+)\.zip
    }

%prep
    %setup -q -n nex3-sass-%{V_git}

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
       $RPM_BUILD_ROOT%{l_prefix}/bin \
       $RPM_BUILD_ROOT%{l_prefix}/lib/sass
    for prg in sass sass-convert scss; do
        %{l_shtool} install -c -m 755 \
            -e 's;/usr/bin/env ruby;%{l_prefix}/bin/ruby;g' \
            -e 's;/lib;/lib/sass;g' \
            bin/$prg $RPM_BUILD_ROOT%{l_prefix}/bin/$prg
    done
    %{l_shtool} subst \
        -e 's;\(VERSION_NAME\);sass/\1;g' \
        -e 's;\([^ ]\)\(VERSION[^_]\);\1sass/\2;g' \
        lib/sass/version.rb
    cp -r VERSION* lib/* $RPM_BUILD_ROOT%{l_prefix}/lib/sass/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

