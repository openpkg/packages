##
##  groff.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2002 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2002 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2002 Ralf S. Engelschall <rse@engelschall.com>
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
Name:         groff
Summary:      GNU Roff Typesetting System
URL:          http://www.gnu.org/software/groff/
Vendor:       Free Software Foundation
Packager:     The OpenPKG Project
Distribution: OpenPKG [BASE]
Group:        Text
License:      GPL
Version:      1.18
Release:      20020821

#   list of sources
Source0:      ftp://ftp.gnu.org/gnu/groff/groff-%{version}.tar.gz
Patch0:       groff.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, bison, gcc, texinfo
PreReq:       OpenPKG, openpkg >= 20020206
AutoReq:      no
AutoReqProv:  no

%description
    Groff (GNU Troff) is a document processor which reads plain text
    mixed with formatting commands and produces formatted output.

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CXX="%{l_cxx}" \
    CXXFLAGS="%{l_cflags -O}" \
    %{l_bash} ./configure \
        --prefix=%{l_prefix}
    PATH="`pwd`/src/roff/troff:$PATH"
    PATH="`pwd`/src/roff/groff:$PATH"
    PATH="`pwd`/src/devices/grops:$PATH"
    PATH="`pwd`/workaround:$PATH"
    mkdir workaround
    for tool in xpmtoppm pnmdepth pnmtopng pnmtops; do
        ( echo "#!/bin/sh"
          echo "echo \"use of (non-existing) tool \\\"$tool\\\" disabled by OpenPKG\""
          echo "exit 0"
        ) >workaround/$tool
        chmod a+x workaround/$tool
    done
    %{l_make} %{l_mflags} \
        datasubdir='$(dataprogramdir)'

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}
    %{l_make} %{l_mflags} install \
        datasubdir='$(dataprogramdir)' \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix}
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/doc
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

# FIXME: /usr/sbin/install-info --info-dir=/ltmp/openpkg-dv5-ix86-linux2.2/TMP/groff-1.18-root/re/info /ltmp/openpkg-dv5-ix86-linux2.2/TMP/groff-1.18-root/re/info/groff
# FIXME: failes with error "failed to lock dir for editing! No such file or directory"
# FIXME: where install-info is a perl script and the code snippet around the problem is a link("$infodir/dir","$infodir/dir.lock")
# FIXME: The $infodir exists but the $infodir/dir (file?) does not. I don't know where it should come from
# FIXME: $ cd /ltmp/openpkg-dv5-ix86-linux2.2/TMP/groff-1.18-root/re; ls -ld info info/dir
# FIXME: drwxr-xr-x    2 rse      rse          4096 Aug 16 14:43 info
# FIXME: ls: info/dir: No such file or directory
