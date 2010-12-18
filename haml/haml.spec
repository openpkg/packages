##
##  haml.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2010 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         haml
Summary:      HAML/SASS Languages for HTML/CSS
URL:          http://haml-lang.com/
Vendor:       Hampton Catlin, Nathan Weizenbaum, Chris Eppstein
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Web
License:      MIT
Version:      3.0.25
Release:      20101218

#   list of sources
Source0:      http://files.rubyforge.vm.bytemark.co.uk/haml/haml-%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101, ruby

%description
    HAML is a markup language that is used to cleanly and simply
    describe the HTML of any web document without the use of inline
    code. SASS makes CSS fun again. It is an extension of CSS3, adding
    nested rules, variables, mixins, selector inheritance, and more.
    It's translated to well-formatted, standard CSS using the command
    line tool or a web-framework plugin.

%track
    prog haml = {
        version   = %{version}
        url       = http://rubyforge.org/frs/?group_id=2760
        regex     = haml-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
       $RPM_BUILD_ROOT%{l_prefix}/bin \
       $RPM_BUILD_ROOT%{l_prefix}/lib/haml
    for prg in css2sass haml html2haml sass sass-convert; do
        %{l_shtool} install -c -m 755 \
            -e 's;/usr/bin/env ruby;%{l_prefix}/bin/ruby;g' \
            -e 's;/lib;/lib/haml;g' \
            bin/$prg $RPM_BUILD_ROOT%{l_prefix}/bin/$prg
    done
    %{l_shtool} subst \
        -e 's;\(VERSION_NAME\);haml/\1;g' \
        -e 's;\(VERSION[^_]\);haml/\1;g' \
        lib/haml/version.rb
    cp -r VERSION* lib/* $RPM_BUILD_ROOT%{l_prefix}/lib/haml/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

