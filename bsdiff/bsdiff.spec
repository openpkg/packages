##
##  bsdiff.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
Name:         bsdiff
Summary:      Binary Difference and Patching Tools
URL:          http://www.daemonology.net/bsdiff/
Vendor:       Colin Percival
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Utility
License:      BSD Protection License
Version:      4.2
Release:      20040712

#   list of sources
Source0:      http://www.daemonology.net/bsdiff/bsdiff-%{version}.tar.gz
Patch0:       bsdiff.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc
PreReq:       OpenPKG, openpkg >= 20040130, bzip2
AutoReq:      no
AutoReqProv:  no

%description
    bsdiff and bspatch are tools for building and applying patches to
    binary files. By using suffix sorting (specifically, Larsson and
    Sadakane's qsufsort) and taking advantage of how executable files
    change, bsdiff routinely produces binary patches 50-80% smaller than
    those produced by Xdelta, and 15% smaller than those produced by
    .RTPatch (a commercial patch tool).

%track
    prog bsdiff = {
        version   = %{version}
        url       = http://www.daemonology.net/bsdiff/
        regex     = bsdiff-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e 's;/usr/bin/bzip2;%{l_prefix}/bin/bzip2;g' \
        bsdiff.c bspatch.c

%build
    %{l_cc} %{l_cflags -O} -I. -o bsdiff bsdiff.c
    %{l_cc} %{l_cflags -O} -I. -o bspatch bspatch.c

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        bsdiff bspatch $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        bsdiff.1 bspatch.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

