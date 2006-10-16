##
##  rdesktop.spec -- OpenPKG RPM Package Specification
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
Name:         rdesktop
Summary:      Windows 2000 and Terminal Services RDP client.
URL:          http://www.rdesktop.org/
Vendor:       Matt Chapman
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        XWindow
License:      GPL
Version:      1.5.0
Release:      20061016

#   list of sources
Source0:      http://switch.dl.sourceforge.net/sourceforge/rdesktop/rdesktop-%{version}.tar.gz
Patch0:       rdesktop.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, make, gcc
PreReq:       OpenPKG, openpkg >= 20040130, X11
BuildPreReq:  openssl, libiconv
PreReq:       openssl, libiconv
AutoReq:      no
AutoReqProv:  no

%description
    rdesktop is an open source client for Windows NT Terminal Server and
    Windows 2000 Terminal Services, capable of natively speaking Remote
    Desktop Protocol (RDP) in order to present the user's NT desktop.
    Unlike Citrix ICA, no server extensions are required.

%track
    prog rdesktop = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/rdesktop/
        regex     = rdesktop-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc} %{l_cflags -O} %{l_cppflags}" \
    ./configure \
        --prefix=$RPM_BUILD_ROOT%{l_prefix} \
        --with-openssl=%{l_prefix} \
        --with-libiconv-prefix=%{l_prefix} \
        --with-x=`%{l_rc} --query x11_libdir`/..
    %{l_make} %{l_mflags} \
        CC="%{l_cc} %{l_cflags -O} %{l_cppflags}" \
        KEYMAP_PATH=%{l_prefix}/share/rdesktop/keymaps/

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/share/rdesktop/keymaps
    %{l_shtool} install -c -s -m 755 \
        rdesktop $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        doc/rdesktop.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    for f in \
        keymaps/?? \
        keymaps/??-?? \
        keymaps/common \
        keymaps/modifiers ; do
        %{l_shtool} install -c -m 644 \
            $f $RPM_BUILD_ROOT%{l_prefix}/share/rdesktop/keymaps/
    done
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

