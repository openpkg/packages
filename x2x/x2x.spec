##
##  x2x.spec -- OpenPKG RPM Specification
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
Name:         x2x
Summary:      X11 to X11 Connection
URL:          ftp://ftp.digital.com/pub/Digital/SRC/x2x/
Vendor:       David Chaiken
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        EVAL
Group:        X11
License:      X11
Version:      1.27
Release:      20040828

#   list of sources
Source0:      ftp://ftp.digital.com/pub/Digital/SRC/x2x/x2x-%{version}.tar.gz
Patch0:       x2x.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, X11
PreReq:       OpenPKG, openpkg >= 20040130, X11
AutoReq:      no
AutoReqProv:  no

%description
    X2X links two X displays together, simulating a multi-headed
    display. The pointer can be warped between displays, or, depending
    on how you start X2X, can slide from one display to the other when
    it runs off the edge of the screen. Keyboard focus also moves
    between displays and the X selection propagates around, too. At
    least one of the displays involved (specifically, the one being
    controlled remotely) must support the XTEST extension. X2X is useful
    when you have two displays on the same desk, as you can use a single
    keyboard and mouse to control both.

%track
    prog x2x = {
        version   = %{version}
        url       = ftp://ftp.digital.com/pub/Digital/SRC/x2x/
        regex     = x2x-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    #   enable X11 applications
    PATH="$PATH:`%{l_prefix}/etc/rc --query x11_bindir`"

    #   emulate "xmkmf -a"
    x11config=`%{l_prefix}/etc/rc --query x11_libdir`/X11/config
    imake -DHasGcc2 -UHasSunC -DUseInstalled -I$x11config
    %{l_make} Makefiles IMAKE_DEFINES="-DHasGcc2 -UHasSunC"

    #   build package
    %{l_make} %{l_mflags} x2x

%install
    #   install package
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_shtool} install -c -s -m 755 \
        x2x $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        x2x.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

