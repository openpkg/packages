##
##  perl-comp.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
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
%define       V_compress_zlib        1.33
%define       V_compress_lzo         1.08
%define       V_compress_bzip2       1.00
%define       V_io_zlib              1.01

#   package information
Name:         perl-comp
Summary:      Perl Modules for use with Compression
URL:          http://www.cpan.org/
Vendor:       Perl Community
Packager:     The OpenPKG Project
Distribution: OpenPKG [BASE]
Group:        Language
License:      GPL/Artistic
Version:      20040119
Release:      20040119

#   list of sources
Source0:      http://www.cpan.org/modules/by-module/Compress/Compress-Zlib-%{V_compress_zlib}.tar.gz
Source1:      http://www.cpan.org/modules/by-module/Compress/Compress-LZO-%{V_compress_lzo}.tar.gz
Source2:      http://www.cpan.org/modules/by-module/Compress/Compress-Bzip2-%{V_compress_bzip2}.tar.gz
Source3:      http://www.cpan.org/modules/by-module/IO/IO-Zlib-%{V_io_zlib}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030708, perl, perl-openpkg
PreReq:       OpenPKG, openpkg >= 20030708, perl, perl-openpkg
BuildPreReq:  bzip2, zlib, lzo
PreReq:       bzip2, zlib, lzo
AutoReq:      no
AutoReqProv:  no

%description
    Perl modules for use with Compression:
    - Compress::Zlib (%{V_compress_zlib})
    - Compress::LZO (%{V_compress_lzo})
    - Compress::Bzip2 (%{V_compress_bzip2})
    - IO::Zlib (%{V_io_zlib})

%prep
    %setup0 -q -c
    %setup1 -q -T -D -a 1
    %setup2 -q -T -D -a 2
    %setup3 -q -T -D -a 3

%build

%install
    #   perform common prolog operations
    %{l_prefix}/bin/perl-openpkg prolog

    #   build and install individual modules
    ( cd Compress-Zlib-%{V_compress_zlib}
      %{l_shtool} subst \
          -e 's;ZLIB_LIB/zlib\.h;ZLIB_INCLUDE/zlib.h;g' \
          Makefile.PL
      %{l_shtool} subst \
          -e 's;^\(BUILD_ZLIB[^=]*\)=.*;\1= False;' \
          -e 's;^\(LIB[^=]*\)=.*;\1= %{l_prefix}/lib;' \
          -e 's;^\(INCLUDE[^=]*\)=.*;\1= %{l_prefix}/include;' \
          config.in
      %{l_prefix}/bin/perl-openpkg install
    ) || exit $?
    ( cd Compress-LZO-%{V_compress_lzo}
      %{l_shtool} subst \
          -e 's:^#\($LZO_INCLUDE[^=]*\)=.*:\1= "%{l_cppflags lzo}";:' \
          -e 's:^#\($LZO_LIB[^=]*\)=.*:\1= "%{l_ldflags}";:' \
          Makefile.PL
      %{l_prefix}/bin/perl-openpkg install
    ) || exit $?
    ( cd Compress-Bzip2-%{V_compress_bzip2}
      %{l_shtool} subst \
          -e 's:^#\($Bzip2_INCLUDE[^=]*\)=.*:\1= "%{l_cppflags}";:' \
          -e 's:^#\($Bzip2_LIB[^=]*\)=.*:\1= "%{l_ldflags}";:' \
          Makefile.PL
      %{l_prefix}/bin/perl-openpkg install
    ) || exit $?
    ( cd IO-Zlib-%{V_io_zlib}
      %{l_prefix}/bin/perl-openpkg install
    ) || exit $?

    #   perform common epilog operations
    %{l_prefix}/bin/perl-openpkg epilog

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

