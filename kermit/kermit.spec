##
##  kermit.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2001 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2001 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2001 Ralf S. Engelschall <rse@engelschall.com>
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
Name:         kermit
Summary:      The KERMIT Communication Package
URL:          http://www.kermit-project.org/
Vendor:       Columbia Univerity
Packager:     The OpenPKG Project
Distribution: OpenPKG [REL]
Group:        Communication
License:      GPL
Version:      8.0.200
Release:      20011201.0

#   list of sources
Source0:      ftp://kermit.columbia.edu/kermit/archive/cku197.tar.gz
Source1:      ftp://kermit.columbia.edu/kermit/test/tar/cku200b04.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20011126.0, gcc
PreReq:       OpenPKG, openpkg >= 20011126.0
AutoReq:      no
AutoReqProv:  no

%description
    C-Kermit is a combined serial and network communication software package
    offering a consistent, medium-independent, cross-platform approach to
    connection establishment, terminal sessions, file transfer, character-set
    translation, numeric and alphanumeric paging, and automation of
    communication tasks. 

%prep
    %setup0 -q -c -n kermit-%{version}
    %setup1 -q -T -D -a 1

%build
    PATH="%{l_prefix}/bin:$PATH"; export PATH
    %{l_rpmtool} subst \
        's;-g -O -Usun -DSVR4;-g -Usun -DSVR4;g' \
        -- makefile
    case "%{l_target}" in
        *-freebsd*    ) os="freebsd4"   ;;
        *-solaris2.7* ) os="solaris7g"  ;;
        *-solaris2.8* ) os="solaris8g"  ;;
        *-solaris*    ) os="solaris2xg" ;;
        *-linux*      ) os="linux"      ;;
    esac
    %{l_make} %{l_mflags -O} -f makefile \
        CC="%{l_cc}" \
        CFLAGS="%{l_cflags -O}" \
        BINDIR=%{l_prefix}/bin \
        MANDIR=%{l_prefix}/man/man1 MANEXT=1 \
        INFODIR=%{l_prefix}/share/kermit \
        $os manpage

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/share/kermit
    %{l_make} %{l_mflags} -f makefile \
        BINDIR=%{l_prefix}/bin \
        MANDIR=%{l_prefix}/man/man1 MANEXT=1 \
        INFODIR=$RPM_BUILD_ROOT%{l_prefix}/share/kermit \
        DESTDIR=$RPM_BUILD_ROOT \
        install
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

