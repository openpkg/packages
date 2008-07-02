##
##  patchutils.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2008 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         patchutils
Summary:      Patch Utilities
URL:          http://cyberelk.net/tim/patchutils/
Vendor:       Tim Waugh
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Patching
License:      GPL
Version:      0.3.0
Release:      20080702

#   list of sources
Source0:      http://cyberelk.net/tim/data/patchutils/stable/patchutils-%{version}.tar.bz2
Patch0:       patchutils.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, patch, diffutils, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130, patch, diffutils, perl, mktemp
AutoReq:      no
AutoReqProv:  no

%description
    Patchutils is a small collection of programs that operate on
    patch files. Interdiff generates an incremental patch from two
    patches against a common source. For example, if you have applied
    a pre-patch to a source tree, and wish to apply another pre-patch
    (which is against the same original source tree), you can use
    interdiff to generate the patch that you need to apply. You can also
    use this to review changes between two pre-patches. Combinediff
    generates a single patch from two incremental patches, allowing you
    to merge patches together. The resulting patch file only alters each
    file once. Filterdiff will select the portions of a patch file that
    apply to files matching (or, alternatively, not matching) a shell
    wildcard. Fixcvsdiff is for correcting the output of 'cvs diff'.
    Rediff corrects hand-edited patches, by comparing the original patch
    with the modified one and adjusting the offsets and counts. Lsdiff
    displays a short listing of affected files in a patch file, along
    with (optionally) the line numbers of the start of each patch.
    Splitdiff separates out patches from a patch file so that each new
    patch file only alters any given file once. In this way, a file
    containing several incremental patches can be split into individual
    incremental patches.

%track
    prog patchutils = {
        version   = %{version}
        url       = http://cyberelk.net/tim/data/patchutils/stable/
        regex     = patchutils-(\d+\.\d+\.\d+)\.tar\.bz2
    }

%prep
    %setup -q
    %patch -p0
    rm -f gendiff.in.orig

%build
    %{l_shtool} subst \
        -e 's;/bin/bash;%{l_bash};g' \
        editdiff.in espdiff.in gendiff.in tests/combine[23]/run-test
    %{l_shtool} subst \
        -e 's;diff;%{l_prefix}/bin/diff;g' \
        gendiff.in tests/combine[23]/run-test
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    PERL="%{l_prefix}/bin/perl" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --with-diff=%{l_prefix}/bin/diff \
        --with-patch=%{l_prefix}/bin/patch \
        --disable-nls
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix} \
        mandir=$RPM_BUILD_ROOT%{l_prefix}/man
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

