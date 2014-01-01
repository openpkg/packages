##
##  gcal.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2014 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         gcal
Summary:      GNU Calendar Utility
URL:          http://www.gnu.org/software/gcal/
Vendor:       Thomas Esken
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Calendar
License:      GPL
Version:      3.6.3
Release:      20130330

#   list of sources
Source0:      http://ftp.gnu.org/gnu/gcal/gcal-%{version}.tar.xz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20120101, perl, make
PreReq:       OpenPKG, openpkg >= 20120101
BuildPreReq:  ncurses
PreReq:       ncurses

%description
    Gcal is a program for calculating and printing calendars. Gcal
    displays hybrid and proleptic Julian and Gregorian calendar sheets,
    respectively for one month, three months, or a whole year. It also
    displays eternal holiday lists for many countries around the globe,
    and features a very powerful creation of fixed date liststhat can be
    used for reminding purposes. Gcal can calculate various astronomical
    data and times of the Sun and the Moon for pleasure at any location,
    precisely enough for most civil purposes. Gcal supports some other
    calendar systems, for example, the Chinese and Japanese calendars,
    the Hebrew calendar, and the civil Islamic calendar, too.

%track
    prog gcal = {
        version   = %{version}
        url       = http://ftp.gnu.org/gnu/gcal/
        regex     = gcal-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --infodir=%{l_prefix}/info \
        --disable-nls
    %{l_make} %{l_mflags -O}

%install
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/info/dir
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/charset.alias
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

