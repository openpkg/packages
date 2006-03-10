##
##  perl-gfx.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2006 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2006 Ralf S. Engelschall <http://engelschall.com/>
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
%define       V_perl          5.8.8
%define       V_image_info    1.18
%define       V_image_size    2.992
%define       V_ps_simple     0.07

#   package information
Name:         perl-gfx
Summary:      Perl Modules for use with Graphics
URL:          http://www.cpan.org/
Vendor:       Perl Community
Packager:     OpenPKG
Distribution: OpenPKG
Class:        BASE
Group:        Language
License:      GPL/Artistic
Version:      %{V_perl}
Release:      20060310

#   list of sources
Source0:      http://www.cpan.org/modules/by-module/Image/Image-Info-%{V_image_info}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/Image/Image-Size-%{V_image_size}.tar.gz
Source2:      http://www.cpan.org/modules/by-module/PostScript/PostScript-Simple-%{V_ps_simple}.tar.gz
Patch0:       perl-gfx.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl >= %{V_perl}, perl-openpkg >= %{V_perl}-20040126
PreReq:       OpenPKG, openpkg >= 20040130, perl >= %{V_perl}
BuildPreReq:  perl-ds
PreReq:       perl-ds
AutoReq:      no
AutoReqProv:  no

%description
    Perl modules for use with Graphics:
    - Image::Info (%{V_image_info})
    - Image::Size (%{V_image_size})
    - Postscript::Simple (%{V_ps_simple})

%track
    prog perl-gfx:Image-Info = {
        comment   = "rse: 1.19: broken Makefile.PL/Build.PL"
        version   = %{V_image_info}
        url       = http://www.cpan.org/modules/by-module/Image/
        regex     = Image-Info-(__VER__)\.tar\.gz
    }
    prog perl-gfx:Image-Size = {
        version   = %{V_image_size}
        url       = http://www.cpan.org/modules/by-module/Image/
        regex     = Image-Size-(__VER__)\.tar\.gz
    }
    prog perl-gfx:Postscript-Simple = {
        version   = %{V_ps_simple}
        url       = http://www.cpan.org/modules/by-module/PostScript/
        regex     = PostScript-Simple-(\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %patch -p0
    %{l_shtool} subst \
        -e 's;/usr/bin/perl;%{l_prefix}/bin/perl;' \
        PostScript-Simple-%{V_ps_simple}/lib/PostScript/Simple.pm \
        PostScript-Simple-%{V_ps_simple}/lib/PostScript/Simple/EPS.pm

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_prefix}/bin/perl-openpkg prepare
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE0}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE1}  configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE2}  configure build install
    %{l_prefix}/bin/perl-openpkg -F perl-openpkg-files fixate cleanup
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} `cat perl-openpkg-files`

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

