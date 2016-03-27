##
##  ruby-rake.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2016 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         ruby-rake
Summary:      Ruby Build Tool
URL:          https://github.com/ruby/rake/
Vendor:       Jim Weirich
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      MIT
Version:      11.1.2
Release:      20160327

#   list of sources
Source0:      https://github.com/ruby/rake/archive/v%{version}.tar.gz
Source1:      rake.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20140101, ruby
PreReq:       OpenPKG, openpkg >= 20140101, ruby

%description
    Rake is a Ruby build tool.

%track
    prog ruby-rake = {
        version   = %{version}
        url       = https://github.com/ruby/rake/releases
        regex     = v(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n rake-%{version}

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/rake
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rake.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/rake
    %{l_shtool} install -c -m 644 \
        doc/rake.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    cp -rp bin lib rakelib \
        $RPM_BUILD_ROOT%{l_prefix}/lib/rake/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

