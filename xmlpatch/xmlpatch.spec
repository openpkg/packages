##
##  xmlpatch.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2012 OpenPKG Foundation e.V. <http://openpkg.net/>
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

#   package version
%define       V_opkg   0.2
%define       V_dist   v0.2-6-g0db6427
%define       V_subdir 0db6427

#   package information
Name:         xmlpatch
Summary:      XML Patching Tool
URL:          http://malat.biz/view/Projects/XMLPatch
Vendor:       Petr Malat
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        XML
License:      GPL
Version:      %{V_opkg}
Release:      20111211

#   list of sources
Source0:      https://download.github.com/petris-xmlpatch-%{V_dist}.tar.gz
Patch0:       xmlpatch.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, pkgconfig, make
PreReq:       OpenPKG, openpkg >= 20100101
BuildPreReq:  libxmlpatch
PreReq:       libxmlpatch

%description
    xmlpatch takes a patch file patchfile containing a list of changes
    and applies them on the files specified in the patchfile or on the
    file origfile if it is specified. Normally the patched versions are
    put in place of the originals, but backups can be made.

%track
    prog xmlpatch = {
        version   = %{version}
        url       = http://malat.biz/view/Projects/XMLPatch
        regex     = xmlpatch-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n petris-xmlpatch-%{V_subdir}
    %patch -p0

%build
    ( cd src
      %{l_make} %{l_mflags} \
          CC="%{l_cc} %{l_cflags -O}"
    ) || exit $?

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        src/xmlpatch $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        doc/xmlpatch.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

