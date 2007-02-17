##
##  perl-comp.spec -- OpenPKG RPM Package Specification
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

#   versions of individual parts
%define       V_perl                 5.8.8
%define       V_compress_zlib        1.42
%define       V_compress_lzo         1.08
%define       V_compress_bzip2       2.09
%define       V_compress_lzf         1.71
%define       V_io_zlib              1.04

#   package information
Name:         perl-comp
Summary:      Perl Modules for use with Compression
URL:          http://www.cpan.org/
Vendor:       Perl Community
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Perl
License:      GPL/Artistic
Version:      %{V_perl}
Release:      20070217

#   list of sources
Source0:      http://www.cpan.org/modules/by-module/Compress/Compress-Zlib-%{V_compress_zlib}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/Compress/Compress-LZO-%{V_compress_lzo}.tar.gz
Source2:      http://www.cpan.org/authors/id/A/AR/ARJAY/Compress-Bzip2-%{V_compress_bzip2}.tar.gz
Source3:      http://www.cpan.org/modules/by-module/IO/IO-Zlib-%{V_io_zlib}.tar.gz
Source4:      http://www.cpan.org/modules/by-module/Compress/Compress-LZF-%{V_compress_lzf}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl >= %{V_perl}, perl-openpkg >= %{V_perl}-20040126
PreReq:       OpenPKG, openpkg >= 20040130, perl >= %{V_perl}
BuildPreReq:  bzip2, zlib, lzo
PreReq:       bzip2, zlib, lzo
AutoReq:      no
AutoReqProv:  no

%description
    Perl modules for use with Compression:
    - Compress::Zlib (%{V_compress_zlib})
    - Compress::LZO (%{V_compress_lzo})
    - Compress::Bzip2 (%{V_compress_bzip2})
    - Compress::LZF (%{V_compress_lzf})
    - IO::Zlib (%{V_io_zlib})

%track
    prog perl-comp:Compress-Bzip2 = {
        version   = %{V_compress_bzip2}
        url       = http://www.cpan.org/authors/id/A/AR/ARJAY/
        regex     = Compress-Bzip2-(__VER__)\.tar\.gz
    }
    prog perl-comp:Compress-LZO = {
        version   = %{V_compress_lzo}
        url       = http://www.cpan.org/modules/by-module/Compress/
        regex     = Compress-LZO-(__VER__)\.tar\.gz
    }
    prog perl-comp:Compress-Zlib = {
        version   = %{V_compress_zlib}
        url       = http://www.cpan.org/modules/by-module/Compress/
        regex     = Compress-Zlib-(__VER__)\.tar\.gz
    }
    prog perl-comp:Compress-LZF = {
        version   = %{V_compress_lzf}0
        url       = http://www.cpan.org/modules/by-module/Compress/
        regex     = Compress-LZF-(__VER__)\.tar\.gz
        transform = "s/^(\\d+\\.\\d)$/${1}0/; $_"
    }
    prog perl-comp:IO-Zlib = {
        version   = %{V_io_zlib}
        url       = http://www.cpan.org/modules/by-module/IO/
        regex     = IO-Zlib-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -T -D -a 1
    %setup -q -T -D -a 2
    %setup -q -T -D -a 3
    %setup -q -T -D -a 4

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_prefix}/bin/perl-openpkg prepare
    ( echo "BUILD_ZLIB = False"
      echo "INCLUDE    = %{l_prefix}/include"
      echo "LIB        = %{l_prefix}/lib"
    ) >>Compress-Zlib-%{V_compress_zlib}/config.in
    ( cd Compress-LZO-%{V_compress_lzo}
      %{l_shtool} subst \
          -e 's:^#\($LZO_INCLUDE[^=]*\)=.*:\1= "%{l_cppflags lzo}";:' \
          -e 's:^#\($LZO_LIB[^=]*\)=.*:\1= "%{l_ldflags}";:' \
          Makefile.PL
    ) || exit $?
    ( echo "BUILD_BZLIB   = False"
      echo "BZLIB_INCLUDE = %{l_prefix}/include"
      echo "BZLIB_LIB     = %{l_prefix}/lib"
      echo "BZLIB_BIN     = %{l_prefix}/bin"
    ) >>Compress-Bzip2-%{V_compress_bzip2}/config.in
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE0} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE1} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE2} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE3} configure build install
    %{l_prefix}/bin/perl-openpkg -d %{SOURCE4} configure build install
    %{l_prefix}/bin/perl-openpkg -F perl-openpkg-files fixate cleanup
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std} `cat perl-openpkg-files`

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

