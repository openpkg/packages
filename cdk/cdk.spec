##
##  cdk.spec -- OpenPKG RPM Specification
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
Name:         cdk
Summary:      Curses Development Kit
URL:          http://www.vexus.ca/CDK.html
Vendor:       Mike Glover
Packager:     The OpenPKG Project
Distribution: OpenPKG [EXP]
Group:        Terminal
License:      BSD
Version:      4.9.10
Release:      20020115

#   list of sources
Source0:      http://www.vexus.ca/release/cdk.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20011227, ncurses, fileutils
PreReq:       OpenPKG, openpkg >= 20011227
AutoReq:      no
AutoReqProv:  no

%description
    The Curses Development Kit is a library providing widgets for text based
    applications.

%prep
    %setup -q 

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix}
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT

    #    make install requires a basic set of directories
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/include \
        $RPM_BUILD_ROOT%{l_prefix}/lib \
        $RPM_BUILD_ROOT%{l_prefix}/man/man3

    #   installation
    %{l_make} %{l_mflags} install \
        INSTALL=%{l_prefix}/bin/install \
        INSTALL_DIR=$RPM_BUILD_ROOT%{l_prefix}

    #   clean up the installation
    for i in BUGS EXPANDING NOTES TODO COPYING INSTALL README; do
        rm -f $RPM_BUILD_ROOT%{l_prefix}/include/cdk/$i 2> /dev/null || true
    done

    #   adjust permissions
    find $RPM_BUILD_ROOT%{l_prefix} -type d -exec chmod 755 {} \;
    find $RPM_BUILD_ROOT%{l_prefix} -type f -exec chmod 644 {} \;

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

