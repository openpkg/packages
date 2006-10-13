##
##  ncompress.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         ncompress
Summary:      Classical Unix LZW Compression
URL:          ftp://ftp.ibiblio.org/pub/linux/utils/compress/
Vendor:       James A. Woods et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Compression
License:      Public Domain
Version:      4.2.4
Release:      20061013

#   list of sources
Source0:      ftp://ftp.ibiblio.org/pub/linux/utils/compress/ncompress-%{version}.tar.Z
Patch0:       ncompress.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    Compress is a fast and simple LZW file compressor. Compress does
    not have the highest compression rate, but it is one of the fastest
    programs to compress data. Compress was the defacto standard in the
    1990's in the UNIX community for compressing files.

%track
    prog ncompress = {
        version   = %{version}
        url       = ftp://ftp.ibiblio.org/pub/linux/utils/compress/
        regex     = ncompress-(__VER__)\.tar\.Z
    }

%prep
    %setup -q
    %patch -p0

%build
    cp Makefile.def Makefile
    %{l_make} %{l_mflags} \
        CC="%{l_cc} %{l_cflags -O}" \
        options="-DDIRENT=1 -DUSERMEM=800000 -DREGISTERS=3 -DNOFUNCDEF=1"

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        compress $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        compress.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    ln $RPM_BUILD_ROOT%{l_prefix}/bin/compress \
       $RPM_BUILD_ROOT%{l_prefix}/bin/uncompress
    ln $RPM_BUILD_ROOT%{l_prefix}/man/man1/compress.1 \
       $RPM_BUILD_ROOT%{l_prefix}/man/man1/uncompress.1
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

