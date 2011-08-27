##
##  atool.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2011 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         atool
Summary:      Archiving Tool
URL:          http://www.nongnu.org/atool/
Vendor:       Oskar Liljeblad
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        Archiver
License:      GPL
Version:      0.38.0
Release:      20110827

#   list of sources
Source0:      http://download.savannah.gnu.org/releases/atool/atool-%{version}.tar.gz
Patch0:       atool.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, make, sed
PreReq:       OpenPKG, openpkg >= 20100101, perl

%description
    Atool is a script for managing file archives of various types (tar,
    tar+gzip, zip etc). The main command is probably aunpack, extracting
    files from an archive. It overcomes the dreaded "multiple files in
    archive root" problem by first extracting to a unique subdirectory,
    and then moving back the files if possible. aunpack also prevents
    local files from being overwritten by mistake.

%track
    prog atool = {
        version   = %{version}
        url       = http://download.savannah.gnu.org/releases/atool/
        regex     = atool-(\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e 's;install -d;%{l_shtool} install -d;' \
        -e 's;install -m;%{l_shtool} install -c -m;' \
        -e 's;ln -s -f;ln;g' \
        Makefile.in

%build
    %{l_bash} ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man
    %{l_make} %{l_mflags}

%install
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix} \
        mandir=$RPM_BUILD_ROOT%{l_prefix}/man
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

