##
##  x11-ssh-askpass.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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
Name:         x11-ssh-askpass
Summary:      X11 Pass Phrase Dialog for OpenSSH
URL:          http://www.pobox.com/~jmknoble/software/x11-ssh-askpass/
Vendor:       Jim Knoble
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        PLUS
Group:        Security
License:      GPL
Version:      1.2.4.1
Release:      20040207

#   list of sources
Source0:      http://www.pobox.com/~jmknoble/software/x11-ssh-askpass/x11-ssh-askpass-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11, gcc
PreReq:       OpenPKG, openpkg >= 20040130, X11
AutoReq:      no
AutoReqProv:  no

%description
    ssh-askpass is a lightweight passphrase dialog for OpenSSH or other
    variants of SSH. It uses only the stock X11 libraries (libX11,
    libXt) for its user interface.

%track
    prog x11-ssh-askpass = {
        version   = %{version}
        url       = http://www.pobox.com/~jmknoble/software/x11-ssh-askpass/
        regex     = x11-ssh-askpass-(1\.[\d.]+)\.tar\.gz
    }

%prep
    %setup -q -n x11-ssh-askpass-%{version}

%build
    x11_bindir=`%{l_prefix}/etc/rc --query x11_bindir`
    PATH="$x11_bindir:$PATH"
    %{l_shtool} subst \
        -e 's;rgb:70/80/90;rgb:ff/33/33;g' \
        SshAskpass-1337.ad
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-app-defaults=SshAskpass-1337.ad \
        --disable-installing-app-defaults
    x11config=`%{l_prefix}/etc/rc --query x11_libdir`/X11/config
    imake -DHasGcc2 -UHasSunC -DUseInstalled -I$x11config
    %{l_make} %{l_mflags} \
        SshAskpass_ad.h \
        x11-ssh-askpass \
        x11-ssh-askpass.man

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        x11-ssh-askpass $RPM_BUILD_ROOT%{l_prefix}/bin/x11-ssh-askpass
    %{l_shtool} install -c -m 644 \
        x11-ssh-askpass.man $RPM_BUILD_ROOT%{l_prefix}/man/man1/x11-ssh-askpass.1
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

