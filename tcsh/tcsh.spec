##
##  tcsh.spec -- OpenPKG RPM Specification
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
Name:         tcsh
Summary:      TENEX C-Shell
URL:          http://www2.wbs.ne.jp/~znc/tcsh/
Vendor:       Christos Zoulas, William Joy et al.
Packager:     The OpenPKG Project
Distribution: OpenPKG [EXP]
Group:        Shell
License:      BSD
Version:      6.11
Release:      20011122.0

#   list of sources
Source0:      ftp://ftp.astron.com/pub/tcsh/tcsh-%{version}.tar.gz
#Source0:      ftp://ftp.fujitsu.co.jp/pub/misc/shells/tcsh/tcsh-%{version}.tgz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 0.9-20011025.0
PreReq:       OpenPKG, openpkg >= 0.9-20011025.0
AutoReq:      no
AutoReqProv:  no

%description
    TCSH is an enhanced but completely compatible version of the
    Berkeley UNIX C shell, csh(1). It is a command language interpreter
    usable both as an interactive login shell and a shell script command
    processor. It includes a command-line editor, programmable word
    completion, spelling correction, a history mechanism, job control
    and a C-like syntax.

%prep
    %setup -q -n tcsh-%{version}.00

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 $RPM_BUILD_ROOT%{l_prefix}
    %{l_make} %{l_mflags} install install.man \
        prefix=$RPM_BUILD_ROOT%{l_prefix}
    chmod -R u+w $RPM_BUILD_ROOT%{l_prefix}
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

%post 
    if [ ".$1" = .1 -a -w /etc/shells ]; then
        cp -p /etc/shells /tmp/shells
        grep -v "$RPM_INSTALL_PREFIX/bin/tcsh" </tmp/shells >/etc/shells
        echo "$RPM_INSTALL_PREFIX/bin/tcsh" >>/etc/shells 
        rm -f /tmp/shells
    fi  

%postun 
    if [ ".$1" = .0 -a -w /etc/shells ]; then
        cp -p /etc/shells /tmp/shells
        grep -v "$RPM_INSTALL_PREFIX/bin/tcsh" </tmp/shells >/etc/shells
        rm -f /tmp/shells
    fi

