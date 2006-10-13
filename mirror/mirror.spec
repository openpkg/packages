##
##  mirror.spec -- OpenPKG RPM Package Specification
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
Name:         mirror
Summary:      Batch Client for FTP Mirroring
URL:          http://www.etsimo.uniovi.es/mirror/
Vendor:       Lee McLoughlin
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        BASE
Group:        FTP
License:      BSD
Version:      2.9
Release:      20061013

#   list of sources
Source0:      ftp://ftp.openpkg.org/sources/CPY/ORPHANED/mirror/mirror-%{version}.tar.gz
Source1:      mirror-summary
Source2:      mirror.defaults
Source3:      Makefile
Source4:      mm.config
Source5:      mm.pkgs
Patch0:       mirror.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl
PreReq:       OpenPKG, openpkg >= 20040130
AutoReq:      no
AutoReqProv:  no

%description
    Mirror is a batch client for mirroring FTP areas.

%track
    prog mirror = {
        disabled
        comment   = "rse: orphaned upstream sources, no longer available on the net"
        version   = %{version}
        url       = ftp://ftp.openpkg.org/sources/CPY/mirror/ORPHANED/
        regex     = mirror-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c /mirror-%{version}
    %patch -p0

%build
    for prog in mirror.pl mm.pl do_unlinks.pl pkgs_to_mmin.pl; do
        ( echo '#!%{l_prefix}/bin/perl -s'
          echo 'BEGIN {'
          echo 'unshift(@INC, "%{l_prefix}/libexec/mirror");'
          echo 'unshift(@INC, "%{l_prefix}/etc/mirror");'
          echo '}'
          %{l_sed} -e '1d' $prog
        ) >$prog.new
        mv $prog.new $prog
    done

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/bin
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/mirror
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/libexec/mirror
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/var/mirror
    %{l_shtool} subst -e 's;-g $(GRP);;' -e 's;install ;%{l_shtool} install ;g' makefile
    %{l_make} %{l_mflags} install \
        PLDIR=$RPM_BUILD_ROOT%{l_prefix}/libexec/mirror \
        BINDIR=$RPM_BUILD_ROOT%{l_prefix}/bin \
        MANDIR=$RPM_BUILD_ROOT%{l_prefix}/man/man1
    mv $RPM_BUILD_ROOT%{l_prefix}/bin/do_unlinks \
        $RPM_BUILD_ROOT%{l_prefix}/bin/mirror-unlink
    mv $RPM_BUILD_ROOT%{l_prefix}/bin/pkgs_to_mmin \
        $RPM_BUILD_ROOT%{l_prefix}/bin/mirror-pkg2mmin
    %{l_shtool} install -c -m 755 \
        -e "s;/usr/bin/perl;%{l_prefix}/bin/perl;" \
        %{SOURCE mirror-summary} $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 %{SOURCE mirror.defaults} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/mirror/mirror.defaults
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE Makefile} \
        %{SOURCE mm.config} \
        %{SOURCE mm.pkgs} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/mirror/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/mirror/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

