##
##  mirror.spec -- Portable RPM Specification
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
Name:         mirror
Summary:      Batch Client for FTP Mirroring
URL:          http://sunsite.doc.ic.ac.uk/packages/mirror/
Vendor:       Lee McLoughlin
Packager:     The OpenPKG Project
Distribution: OpenPKG [EXP]
Group:        FTP
License:      BSD
Version:      2.9
Release:      20011122.0

#   list of sources
Source0:      ftp://sunsite.doc.ic.ac.uk/packages/mirror/mirror-%{version}.tar.gz
Patch0:       mirror-%{version}.patch
Source1:      mirror-summary
Source2:      mirror.defaults
Source3:      Makefile
Source4:      mm.config
Source5:      mm.pkgs

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 0.9-20011025.0, perl
PreReq:       OpenPKG, openpkg >= 0.9-20011025.0
AutoReq:      no
AutoReqProv:  no

%description
    Mirror is a batch client for mirroring FTP areas.

%prep
    %setup -q -c /%{name}-%{version}
    %patch -p0

%build
    for prog in mirror.pl mm.pl do_unlinks.pl; do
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
    %{l_rpmtool} subst 's;-g $(GRP);;' -- makefile
    %{l_rpmtool} subst 's;install ;%{l_shtool} install ;g' -- makefile
    %{l_make} %{l_mflags} install \
        PLDIR=$RPM_BUILD_ROOT%{l_prefix}/libexec/mirror \
        BINDIR=$RPM_BUILD_ROOT%{l_prefix}/bin \
        MANDIR=$RPM_BUILD_ROOT%{l_prefix}/man/man1
    mv $RPM_BUILD_ROOT%{l_prefix}/bin/do_unlinks \
        $RPM_BUILD_ROOT%{l_prefix}/bin/mirror-unlink
    mv $RPM_BUILD_ROOT%{l_prefix}/bin/pkgs_to_mmin \
        $RPM_BUILD_ROOT%{l_prefix}/bin/mirror-pkg2mmin 
    %{l_shtool} install -c -m 755 -e "s;/usr/bin/perl;%{l_prefix}/bin/perl;" \
        %{SOURCE mirror-summary} $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 %{SOURCE mirror.defaults} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/mirror/mirror.defaults
    %{l_shtool} install -c -m 644 -e "s;@l_prefix@;%{l_prefix};g" \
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

