##
##  upx.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         upx
Summary:      Ultimate Packer for eXecutables (UPX)
URL:          http://upx.sourceforge.net/
Vendor:       Markus F.X.J. Oberhumer
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Compression
License:      GPL
Version:      2.90
Release:      20070125

#   list of sources
Source0:      http://upx.sourceforge.net/download/unstable/upx-%{version}-src.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc, make, perl
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  ucl
PreReq:       ucl
AutoReq:      no
AutoReqProv:  no

%description
    UPX is a free, portable, extendable, high-performance executable
    packer for several different executable formats. It achieves an
    excellent compression ratio and offers very fast decompression. Your
    executables suffer no memory overhead or other drawbacks because of
    in-place decompression.

%track
    prog upx = {
        version   = %{version}
        url       = http://upx.sourceforge.net/download/unstable/
        regex     = upx-(__VER__)-src\.tar\.gz
    }

%prep
    %setup -q -n upx-%{version}-src

%build
    ( cd src
      %{l_make} %{l_mflags -O} \
          CC="%{l_cc}" \
          LDFLAGS="%{l_ldflags}" \
          UPX_UCLDIR="%{l_prefix}"
    ) || exit $?
    ( cd doc
      pod2man upx.pod >upx.1
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        src/upx.out $RPM_BUILD_ROOT%{l_prefix}/bin/upx
    %{l_shtool} install -c -m 644 \
        doc/upx.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

