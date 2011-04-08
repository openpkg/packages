##
##  bup.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_bup    0.24b
%define       V_git    92b297d
%define       V_dir    d8d6406

#   package information
Name:         bup
Summary:      Large-File Backup Utility
URL:          http://github.com/apenwarr/bup/
Vendor:       "apenwarr"
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Filesystem
License:      GPL
Version:      %{V_bup}
Release:      20110406

#   list of sources
Source0:      https://download.github.com/apenwarr-bup-bup-%{V_bup}-0-g%{V_git}.zip

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101
PreReq:       OpenPKG, openpkg >= 20100101

%description
    BUP is a highly efficient file backup system based on the Git
    "packfile" format.

%track
    prog bup = {
        version   = %{version}
        url       = https://github.com/apenwarr/bup/downloads
        regex     = bup-(__VER__)\.zip
    }

%prep
    %setup -q -n apenwarr-bup-%{V_dir}

%build
    %{l_make} %{l_mflags} \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags}" \
        MANDIR='$(DESTDIR)%{l_prefix}/man' \
        DOCDIR='$(DESTDIR)%{l_prefix}/share/bup' \
        BINDIR='$(DESTDIR)%{l_prefix}/bin' \
        LIBDIR='$(DESTDIR)%{l_prefix}/lib/bup'

%install
    %{l_make} %{l_mflags} install \
        DESTDIR=$RPM_BUILD_ROOT \
        MANDIR='$(DESTDIR)%{l_prefix}/man' \
        DOCDIR='$(DESTDIR)%{l_prefix}/share/bup' \
        BINDIR='$(DESTDIR)%{l_prefix}/bin' \
        LIBDIR='$(DESTDIR)%{l_prefix}/lib/bup'
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

