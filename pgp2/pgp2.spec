##
##  pgp2.spec -- OpenPKG RPM Specification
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

%define       V_short 2.x
%define       V_long  2.6.3i
%define       V_strip 263

#   package information
Name:         pgp2
Summary:      Preety Good Privacy
URL:          http://www.pgpi.org/
Vendor:       Philip Zimmerman
Packager:     The OpenPKG Project
Distribution: OpenPKG [REL]
Group:        Cryptography
License:      GPL
Version:      %{V_long}
Release:      20020621

#   list of sources
Source0:      ftp://ftp.pgpi.org/pub/pgp/%{V_short}/src/pgp%{V_strip}is.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, tar
PreReq:       OpenPKG, openpkg >= 20020206
AutoReq:      no
AutoReqProv:  no

%description
    PGP (Pretty Good Privacy) is a public key encryption program originally
    written by Phil Zimmermann in 1991. This is version %{V_long}, considered
    a classic PGP by some and outdated by others. However, this version of PGP
    is absent of questionable security features implemented in more current
    releases. Because of this, some paranoid PGP users prefer this classic
    version. An article http://senderek.de/security/key-experiments.html
    explains the questionable security features of newer versions of PGP, and
    the reasons that PGP %{V_long} might be the most secure version to date.

%prep
    %setup -c -n pgp-%{V_long}
    %{l_prefix}/bin/tar -xf pgp%{V_strip}ii.tar
    chmod u+w src/fileio.h
    %{l_shtool} subst -e 's;\/usr\/local\/lib\/pgp;%{l_prefix}\/etc\/pgp2;' src/fileio.h

%build
    cd src
    CC="%{l_cc}" CFLAGS="%{l_cflags -O}"
    CFLAGS="%{l_cflags -O}"
    case "%{l_target}" in
        *-freebsd* )
            if ( %{l_cc} --version | egrep -i -e "gcc" ); then
                CFLAGS="$CFLAGS -pthread"
            fi
            ;;
        *-solaris* )
            if ( %{l_cc} --version | egrep -i -e "gcc" ); then
                CFLAGS="$CFLAGS -pthreads"
            fi
            ;;
    esac
    case "%{l_target}" in
        *-freebsd* )
            OS=freebsd
            ;;
        *-linux* )
            OS=linux
            ;;
        *ix86-solaris* )
            OS=solx86gcc
            ;;
        *-solaris* )
            OS=sun4gcc
            ;;
        *)
            echo "Unsupported platform" 1>&2
            exit 1
            ;;
    esac
    %{l_make} %{l_mflags} $OS

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/pgp2

    #   install program and manpage files
    %{l_shtool} install -c -s -m 755 \
        src/pgp $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        doc/pgp.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/

    #   install configuration, language, and help files
    %{l_shtool} install -c -m 644 \
        config.txt language.txt *.hlp $RPM_BUILD_ROOT%{l_prefix}/etc/pgp2/

    #   determine installation files and mark configs
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/pgp2/config.txt'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

