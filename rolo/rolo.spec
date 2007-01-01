##
##  rolo.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2007 OpenPKG Foundation e.V. <http://openpkg.net/>
##  Copyright (c) 2000-2007 Ralf S. Engelschall <http://engelschall.com/>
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

#   package version
%define       V_rolo        011
%define       V_libvc       003
%define       V_muttvcquery 002

#   package information
Name:         rolo
Summary:      Contact Manager
URL:          http://rolo.sourceforge.net/
Vendor:       Andrew Hsu
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Terminal
License:      GPL
Version:      %{V_rolo}
Release:      20061222

#   list of sources
Source0:      http://switch.dl.sourceforge.net/rolo/rolo-%{V_rolo}.tar.gz
Source1:      http://switch.dl.sourceforge.net/rolo/libvc-%{V_libvc}.tar.gz
Source2:      http://switch.dl.sourceforge.net/rolo/mutt_vc_query-%{V_muttvcquery}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, flex, bison
PreReq:       OpenPKG, openpkg >= 20040130
BuildPreReq:  ncurses
PreReq:       ncurses
AutoReq:      no
AutoReqProv:  no

%description
    Rolo keeps track of contacts and displays them with a text-based
    menu. Rolo strives to be a well-constructed tool for complimenting
    text-based email programs-such as mutt(1). It utilizes the vCard 3.0
    format for storing its contacts and it interfaces with the end-user
    through a full-screen front-end.

%track
    prog rolo = {
        version   = %{V_rolo}
        url       = http://prdownloads.sourceforge.net/rolo/
        regex     = rolo-(__VER__)\.tar\.gz
    }
    prog rolo:libvc = {
        version   = %{V_libvc}
        url       = http://prdownloads.sourceforge.net/rolo/
        regex     = libvc-(__VER__)\.tar\.gz
    }
    prog rolo:mutt_vc_query = {
        version   = %{V_muttvcquery}
        url       = http://prdownloads.sourceforge.net/rolo/
        regex     = mutt_vc_query-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -c
    %setup -q -D -T -a 1
    %setup -q -D -T -a 2

%build
    #   build vCard library
    ( cd libvc-%{V_libvc}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="%{l_cppflags}" \
      LDFLAGS="%{l_ldflags}" \
      ./configure \
          --prefix=%{l_prefix} \
          --disable-shared
      %{l_make} %{l_mflags -O}
    ) || exit $?

    #   build Rolo application
    ( cd rolo-%{V_rolo}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="%{l_cppflags} -I`pwd`/../libvc-%{V_libvc}/src" \
      LDFLAGS="%{l_ldflags} -L`pwd`/../libvc-%{V_libvc}/src/.libs" \
      ./configure \
          --prefix=%{l_prefix}
      %{l_make} %{l_mflags -O}
    ) || exit $?

    #   build mutt_vc_query utility
    ( cd mutt_vc_query-%{V_muttvcquery}
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="%{l_cppflags} -I`pwd`/../libvc-%{V_libvc}/src" \
      LDFLAGS="%{l_ldflags} -L`pwd`/../libvc-%{V_libvc}/src/.libs" \
      ./configure \
          --prefix=%{l_prefix}
      %{l_make} %{l_mflags -O}
    ) || exit $?

%install
    rm -rf $RPM_BUILD_ROOT

    #   build vCard library
    ( cd libvc-%{V_libvc}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?

    #   install Rolo application
    ( cd rolo-%{V_rolo}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?

    #   install mutt_vc_query utility
    ( cd mutt_vc_query-%{V_muttvcquery}
      %{l_make} %{l_mflags} install AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"
    ) || exit $?

    #   strip down installation files
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

