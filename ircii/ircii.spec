##
##  ircii.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2005 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <http://engelschall.com/>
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
Name:         ircii
Summary:      Internet Relay Chat (IRC) Client
URL:          http://www.irchelp.org/irchelp/ircii/
Vendor:       Michael Sandrof, Matthew Green
Packager:     OpenPKG
Distribution: OpenPKG
Class:        BASE
Group:        Network
License:      BSD
Version:      20040820
Release:      20050413

#   list of sources
Source0:      ftp://ircii.warped.com/pub/ircII/ircii-%{version}.tar.gz
Source1:      ircii.pl

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, gcc
PreReq:       OpenPKG, openpkg >= 20040130, perl
AutoReq:      no
AutoReqProv:  no

%description
    ircII is the classical Unix IRC client.

%track
    prog ircii = {
        version   = %{version}
        url       = ftp://ircii.warped.com/pub/ircII/
        regex     = ircii-(__VER__)\.tar\.bz2
    }

%prep
    %setup -q

%build
    libs=""
    case "%{l_platform -t}" in
        *-sunos* ) libs="-lsocket -lnsl" ;;
    esac
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    LIBS="$libs" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-ipv6
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    rm  $RPM_BUILD_ROOT%{l_prefix}/bin/irc
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/ircii
    mv  $RPM_BUILD_ROOT%{l_prefix}/bin/irc-%{version} \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/ircii/irc
    strip $RPM_BUILD_ROOT%{l_prefix}/libexec/ircii/irc
    mv  $RPM_BUILD_ROOT%{l_prefix}/man/man1/ircII.1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/irc.1
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE ircii.pl} $RPM_BUILD_ROOT%{l_prefix}/bin/irc
    rm -f "$RPM_BUILD_ROOT%{l_prefix}/share/irc/help/!"
    rm -f "$RPM_BUILD_ROOT%{l_prefix}/share/irc/help/:"
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

