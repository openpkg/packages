##
##  perl-util.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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
%define       V_alias                    2.32
%define       V_attribute_handlers       0.78
%define       V_class_container          0.10
%define       V_class_data_inheritable   0.02
%define       V_class_factory            1.00
%define       V_class_factory_util       1.6
%define       V_class_loader             2.02
%define       V_class_makemethods        1.009
%define       V_class_methodmaker        2.00
%define       V_class_returnvalue        0.52
%define       V_class_xpath              1.3
%define       V_data_locations           5.2-fixed
%define       V_devel_stacktrace         1.04
%define       V_exception_class          1.16
%define       V_geography_countries      1.4
%define       V_object_realize_later     0.15
%define       V_params_validate          0.72
%define       V_startup                  0.103
%define       V_string_divert            0.93
%define       V_test                     1.24
%define       V_test_harness             2.40
%define       V_test_inline              0.16
%define       V_test_manifest            0.92
%define       V_test_simple              0.47

#   package information
Name:         perl-util
Summary:      Perl Modules for general utility usage
URL:          http://www.cpan.org/
Vendor:       Perl Community
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        Language
License:      GPL/Artistic
Version:      20040203
Release:      20040203

#   list of sources
Source0:      http://www.cpan.org/modules/by-module/Test/Test-%{V_test}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/Test/Test-Inline-%{V_test_inline}.tar.gz
Source2:      http://www.cpan.org/modules/by-module/Test/Test-Harness-%{V_test_harness}.tar.gz
Source3:      http://www.cpan.org/modules/by-module/Alias/Alias-%{V_alias}.tar.gz
Source4:      http://www.cpan.org/modules/by-module/Attribute/Attribute-Handlers-%{V_attribute_handlers}.tar.gz
Source5:      http://www.cpan.org/modules/by-module/Attribute/Params-Validate-%{V_params_validate}.tar.gz
Source6:      http://www.cpan.org/modules/by-module/Class/Class-Container-%{V_class_container}.tar.gz
Source7:      http://www.cpan.org/modules/by-module/Class/Class-Data-Inheritable-%{V_class_data_inheritable}.tar.gz
Source8:      http://www.cpan.org/modules/by-module/Class/Class-Factory-%{V_class_factory}.tar.gz
Source9:      http://www.cpan.org/modules/by-module/Class/Class-Factory-Util-%{V_class_factory_util}.tar.gz
Source10:     http://www.cpan.org/modules/by-module/Class/Class-Loader-%{V_class_loader}.tar.gz
Source11:     http://www.cpan.org/modules/by-module/Class/Class-MakeMethods-%{V_class_makemethods}.tar.gz
Source12:     http://www.cpan.org/modules/by-module/Class/Class-MethodMaker-%{V_class_methodmaker}.tar.gz
Source13:     http://www.cpan.org/modules/by-module/Class/Class-XPath-%{V_class_xpath}.tar.gz
Source14:     http://www.cpan.org/modules/by-module/Data/Data-Locations-%{V_data_locations}.tar.gz
Source15:     http://www.cpan.org/modules/by-module/Devel/Devel-StackTrace-%{V_devel_stacktrace}.tar.gz
Source16:     http://www.cpan.org/modules/by-module/Class/Class-ReturnValue-%{V_class_returnvalue}.tar.gz
Source17:     http://www.cpan.org/modules/by-module/Exception/Exception-Class-%{V_exception_class}.tar.gz
Source18:     http://www.cpan.org/modules/by-module/Object/Object-Realize-Later-%{V_object_realize_later}.tar.gz
Source19:     http://www.cpan.org/authors/id/M/MS/MSCHWARTZ/Startup-%{V_startup}.tar.gz
Source20:     http://www.cpan.org/modules/by-module/String/String-Divert-%{V_string_divert}.tar.gz
Source21:     http://www.cpan.org/modules/by-module/Test/Test-Simple-%{V_test_simple}.tar.gz
Source22:     http://www.cpan.org/modules/by-module/Test/Test-Manifest-%{V_test_manifest}.tar.gz
Source23:     http://www.cpan.org/modules/by-module/Geography/Geography-Countries-%{V_geography_countries}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl, perl-openpkg >= 20040126
PreReq:       OpenPKG, openpkg >= 20040130, perl, perl-openpkg >= 20040126
AutoReq:      no
AutoReqProv:  no

%description
    Perl modules for general utility usage:
    - Alias (%{V_alias})
    - Attribute::Handlers (%{V_attribute_handlers})
    - Class::Container (%{V_class_container})
    - Class::Data::Inheritable (%{V_class_data_inheritable})
    - Class::Factory (%{V_class_factory})
    - Class::Factory::Util (%{V_class_factory_util})
    - Class::Loader (%{V_class_loader})
    - Class::MakeMethods (%{V_class_makemethods})
    - Class::MethodMaker (%{V_class_methodmaker})
    - Class::ReturnValue (%{V_class_returnvalue})
    - Class::XPath (%{V_class_xpath})
    - Data::Locations (%{V_data_locations})
    - Devel::StackTrace (%{V_devel_stacktrace})
    - Exception::Class (%{V_exception_class})
    - Geography::Countries (%{V_geography_countries})
    - Object::Realize::Later (%{V_object_realize_later})
    - Params::Validate (%{V_params_validate})
    - Startup (%{V_startup})
    - String::Divert (%{V_string_divert})
    - Test (%{V_test})
    - Test::Harness (%{V_test_harness})
    - Test::Inline (%{V_test_inline})
    - Test::Manifest (%{V_test_manifest})
    - Test::Simple (%{V_test_simple})

%track
    prog perl-util:Alias = {
        version   = 2.32
        url       = http://www.cpan.org/modules/by-module/Alias/
        regex     = Alias-(__VER__)\.tar\.gz
    }
    prog perl-util:Attribute-Handlers = {
        version   = 0.78
        url       = http://www.cpan.org/modules/by-module/Attribute/
        regex     = Attribute-Handlers-(__VER__)\.tar\.gz
    }
    prog perl-util:Class-Container = {
        version   = 0.10
        url       = http://www.cpan.org/modules/by-module/Class/
        regex     = Class-Container-(__VER__)\.tar\.gz
    }
    prog perl-util:Class-Data-Inheritable = {
        version   = 0.02
        url       = http://www.cpan.org/modules/by-module/Class/
        regex     = Class-Data-Inheritable-(__VER__)\.tar\.gz
    }
    prog perl-util:Class-Factory = {
        version   = 1.00
        url       = http://www.cpan.org/modules/by-module/Class/
        regex     = Class-Factory-(__VER__)\.tar\.gz
    }
    prog perl-util:Class-Factory-Util = {
        version   = 1.6
        url       = http://www.cpan.org/modules/by-module/Class/
        regex     = Class-Factory-Util-(__VER__)\.tar\.gz
    }
    prog perl-util:Class-Loader = {
        version   = 2.02
        url       = http://www.cpan.org/modules/by-module/Class/
        regex     = Class-Loader-(__VER__)\.tar\.gz
    }
    prog perl-util:Class-MakeMethods = {
        version   = 1.009
        url       = http://www.cpan.org/modules/by-module/Class/
        regex     = Class-MakeMethods-(__VER__)\.tar\.gz
    }
    prog perl-util:Class-MethodMaker = {
        version   = 2.00
        url       = http://www.cpan.org/modules/by-module/Class/
        regex     = Class-MethodMaker-(__VER__)\.tar\.gz
    }
    prog perl-util:Class-ReturnValue = {
        version   = 0.52
        url       = http://www.cpan.org/modules/by-module/Class/
        regex     = Class-ReturnValue-(__VER__)\.tar\.gz
    }
    prog perl-util:Class-XPath = {
        version   = 1.3
        url       = http://www.cpan.org/modules/by-module/Class/
        regex     = Class-XPath-(__VER__)\.tar\.gz
    }
    prog perl-util:Data-Locations = {
        version   = 5.2-fixed
        url       = http://www.cpan.org/modules/by-module/Data/
        regex     = Data-Locations-(__VER__(-fixed)?)\.tar\.gz
    }
    prog perl-util:Devel-StackTrace = {
        version   = 1.04
        url       = http://www.cpan.org/modules/by-module/Devel/
        regex     = Devel-StackTrace-(__VER__)\.tar\.gz
    }
    prog perl-util:Exception-Class = {
        version   = 1.16
        url       = http://www.cpan.org/modules/by-module/Exception/
        regex     = Exception-Class-(__VER__)\.tar\.gz
    }
    prog perl-util:Geography-Countries = {
        version   = 1.4
        url       = http://www.cpan.org/modules/by-module/Geography/
        regex     = Geography-Countries-(__VER__)\.tar\.gz
    }
    prog perl-util:Object-Realize-Later = {
        version   = 0.15
        url       = http://www.cpan.org/modules/by-module/Object/
        regex     = Object-Realize-Later-(__VER__)\.tar\.gz
    }
    prog perl-util:Params-Validate = {
        version   = 0.72
        url       = http://www.cpan.org/modules/by-module/Attribute/
        regex     = Params-Validate-(__VER__)\.tar\.gz
    }
    prog perl-util:Startup = {
        version   = 0.103
        url       = http://www.cpan.org/authors/id/M/MS/MSCHWARTZ/
        regex     = Startup-(__VER__)\.tar\.gz
    }
    prog perl-util:String-Divert = {
        version   = 0.93
        url       = http://www.cpan.org/modules/by-module/String/
        regex     = String-Divert-(__VER__)\.tar\.gz
    }
    prog perl-util:Test = {
        version   = 1.24
        url       = http://www.cpan.org/modules/by-module/Test/
        regex     = Test-(__VER__)\.tar\.gz
    }
    prog perl-util:Test-Harness = {
        version   = 2.40
        url       = http://www.cpan.org/modules/by-module/Test/
        regex     = Test-Harness-(__VER__)\.tar\.gz
    }
    prog perl-util:Test-Inline = {
        version   = 0.16
        url       = http://www.cpan.org/modules/by-module/Test/
        regex     = Test-Inline-(__VER__)\.tar\.gz
    }
    prog perl-util:Test-Manifest = {
        version   = 0.92
        url       = http://www.cpan.org/modules/by-module/Test/
        regex     = Test-Manifest-(__VER__)\.tar\.gz
    }
    prog perl-util:Test-Simple = {
        version   = 0.47
        url       = http://www.cpan.org/modules/by-module/Test/
        regex     = Test-Simple-(__VER__)\.tar\.gz
    }

%prep
    %setup0  -q -c
    %setup1  -q -T -D -a 1
    %setup2  -q -T -D -a 2
    %setup3  -q -T -D -a 3
    %setup4  -q -T -D -a 4
    %setup5  -q -T -D -a 5
    %setup6  -q -T -D -a 6
    %setup7  -q -T -D -a 7
    %setup8  -q -T -D -a 8
    %setup9  -q -T -D -a 9
    %setup10 -q -T -D -a 10
    %setup11 -q -T -D -a 11
    %setup12 -q -T -D -a 12
    %setup13 -q -T -D -a 13
    %setup14 -q -T -D -a 14
    %setup15 -q -T -D -a 15
    %setup16 -q -T -D -a 16
    %setup17 -q -T -D -a 17
    %setup18 -q -T -D -a 18
    %setup19 -q -T -D -a 19
    %setup20 -q -T -D -a 20
    %setup21 -q -T -D -a 21
    %setup22 -q -T -D -a 22
    %setup23 -q -T -D -a 23

%build

%install
    %{l_prefix}/bin/perl-openpkg prepare
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE0}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE1}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE2}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE3}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE4}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE5}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE6}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE7}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE8}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE9}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE10} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE11} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE12} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE13} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE14} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE15} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE16} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE17} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE18} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE19} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE20} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE21} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE22} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE23} configure build install
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/replace
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/prove
    %{l_prefix}/bin/perl-openpkg -F perl-openpkg-files fixate cleanup
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} `cat perl-openpkg-files`

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

