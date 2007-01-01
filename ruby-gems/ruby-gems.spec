##
##  ruby-gems.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_rubygem          0.9.0
%define       V_rubygem_area_id  126
%define       V_rubygem_file_id  11289

#   package information
Name:         ruby-gems
Summary:      Ruby Packaging Facility
URL:          http://www.ruby-gems.org/
Vendor:       Paul Duncan
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      GPL
Version:      %{V_rubygem}
Release:      20061013

#   list of sources
Source0:      http://rubyforge.org/frs/download.php/%{V_rubygem_file_id}/rubygems-%{V_rubygem}.tgz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, ruby
PreReq:       OpenPKG, openpkg >= 20040130, ruby
AutoReq:      no
AutoReqProv:  no

%description
    RubyGems is the premier Ruby packaging system for publishing and
    managing third party libraries.

%track
    prog ruby-gems = {
        version   = %{V_rubygem}.%{V_rubygem_file_id}
        url       = http://rubyforge.org/frs/?group_id=%{V_rubygem_area_id}
        regex     = /(\d+/rubygems-__VER__)\.tgz
        transform = "s/^(\\d+)\/rubygems-(.+)$/$2.$1/; $_"
    }

%prep
    %setup -q -n rubygems-%{version}

%build
    %{l_prefix}/bin/ruby setup.rb config --prefix=%{l_prefix}
    %{l_prefix}/bin/ruby setup.rb setup

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/lib/ruby/gems/1.8
    %{l_shtool} subst \
        -e "s;Gem.dir;\"${RPM_BUILD_ROOT}/\" + Gem.dir;" \
        post-install.rb
    %{l_prefix}/bin/ruby setup.rb install --prefix=$RPM_BUILD_ROOT
    %{l_shtool} subst \
        -e 's;#!/usr/bin/env ruby;#!%{l_prefix}/bin/ruby;' \
        $RPM_BUILD_ROOT%{l_prefix}/bin/*
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

