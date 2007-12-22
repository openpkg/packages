##
##  dumpasn1.spec -- OpenPKG RPM Package Specification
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
Name:         dumpasn1
Summary:      Abstract Syntax Notation 1 (ASN.1) Format Dumper
URL:          http://www.cs.auckland.ac.nz/~pgut001/
Vendor:       Peter Gutmann
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        PLUS
Group:        Security
License:      OpenSource
Version:      20071222
Release:      20071222

#   list of sources
Source0:      ftp://ftp.openpkg.org/sources/CPY/VERSIONED/dumpasn1/dumpasn1-%{version}.tar.gz
Source1:      dumpasn1.1

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    DumpASN1 is a utility for dumping data encoded using any of the
    Abstract Syntax Notation 1 (ASN.1) encoding rules in a variety of
    user-specified formats.

%track
    prog dumpasn1 = {
        version   = %{version}
        url       = ftp://ftp.openpkg.org/sources/CPY/VERSIONED/dumpasn1/
        regex     = dumpasn1-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c

%build
    %{l_shtool} subst \
        -e 's;/etc/dumpasn1;%{l_prefix}/etc/dumpasn1;g' \
        dumpasn1.c
    %{l_cc} %{l_cflags -O} -o dumpasn1 dumpasn1.c

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/dumpasn1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        dumpasn1 $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        dumpasn1.cfg $RPM_BUILD_ROOT%{l_prefix}/etc/dumpasn1/
    %{l_shtool} install -c -m 644 \
        -e 's;/etc/dumpasn1;%{l_prefix}/etc/dumpasn1;' \
        %{SOURCE dumpasn1.1} $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/dumpasn1/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

