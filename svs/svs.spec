##
##  svs.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2005 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         svs
Summary:      Stupid/Silly/Simple Versioning System
URL:          http://www.ossp.org/pkg/tool/svs/
Vendor:       The OSSP Project
Packager:     OpenPKG
Distribution: OpenPKG
Class:        EVAL
Group:        Converter
License:      MIT-style
Version:      1.0.3
Release:      20050928

#   list of sources
Source0:      ftp://ftp.ossp.org/pkg/tool/svs/svs-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20050615
PreReq:       OpenPKG, openpkg >= 20050615
AutoReq:      no
AutoReqProv:  no

%description
    OSSP svs is a simple frontend to diff(1) and patch(1). It provides
    a convenient way for working with changes on textual files if
    no history tracking and version control is necessary. This is
    especially the case when having to patch pristine vendor sources for
    portability or bugfixing reasons.

%track
    prog svs = {
        version   = %{version}
        url       = ftp://ftp.ossp.org/pkg/tool/svs/
        regex     = svs-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    cp %{l_shtool} .
    %{l_shtool} subst -e 's;diff -u3;diff -U3;' svs.sh

%build
    ./configure \
        --prefix=%{l_prefix}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

