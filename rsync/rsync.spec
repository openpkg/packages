##
##  rsync.spec -- OpenPKG RPM Specification 
##  Copyright (c) 2000-2001 Cable & Wireless Deutschland GmbH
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
Name:         rsync
Summary:      Remote Filesystem Synchronization
URL:          http://rsync.samba.org/
Vendor:       Andrew Tridgell & Paul Mackerras
Packager:     The OpenPKG Project
Distribution: OpenPKG [EXP]
Group:        Filesystem
License:      GPL
Version:      2.4.6
Release:      %{l_branch}.0

#   list of sources
Source0:      http://rsync.samba.org/ftp/rsync/rsync-%{version}.tar.gz
Source1:      rsyncd.conf
Source2:      rsyncd.motd
Source3:      rc.rsyncd
Patch0:       rsync-2.4.6.patch-zlib

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 0.9-20011025.0
PreReq:       OpenPKG, openpkg >= 0.9-20011025.0
AutoReq:      no
AutoReqProv:  no

%description
    Rsync is a replacement for rcp that has many more features. rsync uses the
    "rsync algorithm" which provides a very fast method for bringing remote
    files into sync. It does this by sending just the differences in the files
    across the link, without requiring that both sets of files are present at
    one of the ends of the link beforehand. At first glance this may seem
    impossible because the calculation of diffs between two files normally
    requires local access to both files.

%package      sys
Summary:      Remote Filesystem Synchronization Daemon
Group:        Filesystem
PreReq:       OpenPKG, openpkg >= 0.9-20011025.0 rsync-usr
AutoReq:      no
AutoReqProv:  no
%description  sys
    Rsync is a replacement for rcp that has many more features. rsync uses the
    "rsync algorithm" which provides a very fast method for bringing remote
    files into sync. It does this by sending just the differences in the files
    across the link, without requiring that both sets of files are present at
    one of the ends of the link beforehand. At first glance this may seem
    impossible because the calculation of diffs between two files normally
    requires local access to both files.

%package      usr
Summary:      Remote Filesystem Synchronization Client
Group:        Filesystem
Conflicts:    rsync < 2.4.6-5
AutoReq:      no
AutoReqProv:  no
%description  usr
    Rsync is a replacement for rcp that has many more features. rsync uses the
    "rsync algorithm" which provides a very fast method for bringing remote
    files into sync. It does this by sending just the differences in the files
    across the link, without requiring that both sets of files are present at
    one of the ends of the link beforehand. At first glance this may seem
    impossible because the calculation of diffs between two files normally
    requires local access to both files.

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix}
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/rsync
    %{l_shtool} install -c -m 644 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        -e 's;@l_npusr@;%{l_npusr};g' \
        -e 's;@l_npgrp@;%{l_npgrp};g' \
        -e 's;@version@;%{version};g' \
        %{SOURCE rsyncd.conf} \
        %{SOURCE rsyncd.motd} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rsync/
    %{l_shtool} install -c -m 644 /dev/null \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rsync/rsyncd.passwd
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 \
        -e 's;@l_prefix@;%{l_prefix};g' \
        -e 's;@l_fsusr@;%{l_fsusr};g' \
        -e 's;@l_fsgrp@;%{l_fsgrp};g' \
        %{SOURCE rc.rsyncd} \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}/var/rsync
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/rsync/rsyncd.*'
    egrep -v "/(bin|man1)/"     files > files-sys
    egrep -v "/(etc|man5|var)/" files > files-usr

%files sys -f files-sys
%files usr -f files-usr

%clean
  rm -rf $RPM_BUILD_ROOT

