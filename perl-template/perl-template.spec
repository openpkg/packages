##
##  perl-template.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2009 OpenPKG Foundation e.V. <http://openpkg.net/>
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

#   versions of individual parts
%define       V_perl                            5.10.0
%define       V_template_toolkit                2.20
%define       V_template_plugin_clickable       0.06
%define       V_template_plugin_clickable_email 0.01
%define       V_template_plugin_number_format   1.02

#   package information
Name:         perl-template
Summary:      Perl Modules for use with template processing
URL:          http://www.cpan.org/
Vendor:       Perl Community
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Perl
License:      GPL/Artistic
Version:      %{V_perl}
Release:      20081026

#   list of sources
Source0:      http://www.cpan.org/modules/by-module/Template/Template-Toolkit-%{V_template_toolkit}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/Template/Template-Plugin-Clickable-%{V_template_plugin_clickable}.tar.gz
Source2:      http://www.cpan.org/modules/by-module/Template/Template-Plugin-Clickable-Email-%{V_template_plugin_clickable_email}.tar.gz
Source3:      http://www.cpan.org/modules/by-module/Template/Template-Plugin-Number-Format-%{V_template_plugin_number_format}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl >= %{V_perl}, perl-openpkg >= %{V_perl}-20051031
PreReq:       OpenPKG, openpkg >= 20040130, perl >= %{V_perl}
BuildPreReq:  perl-util, perl-module
PreReq:       perl-util, perl-module
AutoReq:      no
AutoReqProv:  no

%description
    Perl modules for use with template processing:
    - Template::Toolkit (%{V_template_toolkit})
    - Template::Plugin::Clickable (%{V_template_plugin_clickable})
    - Template::Plugin::Clickable::Email (%{V_template_plugin_clickable_email})
    - Template::Plugin::Number::Format (%{V_template_plugin_number_format})

%track
    prog perl-template:Template-Toolkit = {
        version   = %{V_template_toolkit}
        url       = http://www.cpan.org/modules/by-module/Template/
        regex     = Template-Toolkit-(__VER__)\.tar\.gz
    }
    prog perl-template:Template-Plugin-Clickable = {
        version   = %{V_template_plugin_clickable}
        url       = http://www.cpan.org/modules/by-module/Template/
        regex     = Template-Plugin-Clickable-(__VER__)\.tar\.gz
    }
    prog perl-template:Template-Plugin-Clickable-Email = {
        version   = %{V_template_plugin_clickable_email}
        url       = http://www.cpan.org/modules/by-module/Template/
        regex     = Template-Plugin-Clickable-Email-(__VER__)\.tar\.gz
    }
    prog perl-template:Template-Plugin-Number-Format = {
        version   = %{V_template_plugin_number_format}
        url       = http://www.cpan.org/modules/by-module/Template/
        regex     = Template-Plugin-Number-Format-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %setup -q -T -D -a 3

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_prefix}/bin/perl-openpkg prepare
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE0} \
        -A TT_XS_ENABLE=y -A TT_XS_DEFAULT=y -A TT_DBI=n \
        -A TT_QUIET=n -A TT_ACCEPT=y \
        configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE1}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE2}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE3}  configure build install
    %{l_prefix}/bin/perl-openpkg -F perl-openpkg-files fixate cleanup
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} `cat perl-openpkg-files`

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

