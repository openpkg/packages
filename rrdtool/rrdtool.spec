##
##  rrdtool.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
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
Name:         rrdtool
Summary:      Round Robin Database
URL:          http://people.ee.ethz.ch/~oetiker/webtools/rrdtool/
Vendor:       Tobias Oetiker
Packager:     The OpenPKG Project
Distribution: OpenPKG [BASE]
Group:        Database
License:      LGPL
Version:      1.0.43
Release:      20030704

#   list of sources
Source0:      http://people.ee.ethz.ch/~oetiker/webtools/rrdtool/pub/rrdtool-%{version}.tar.gz
Patch0:       rrdtool.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020206, perl, perl-openpkg, gcc
PreReq:       OpenPKG, openpkg >= 20020206, perl
AutoReq:      no
AutoReqProv:  no

%description
    RRD is the Acronym for Round Robin Database. RRD is a system
    to store and display time-series data (i.e. network bandwidth,
    machine-room temperature, server load average). It stores the
    data in a very compact way that will not expand over time, and it
    presents useful graphs by processing the data to enforce a certain
    data density. It can be used either via simple wrapper scripts (from
    shell or Perl) or via frontends that poll network devices and put a
    friendly user interface on it.

%prep
    %setup -q
    %patch -p0

%build
    #   configure package
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-shared

    #   build package
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT

    #   prepare for Perl module
    %{l_prefix}/bin/perl-openpkg prolog

    #   adjust installation procedure for Perl module
    eval `%{l_prefix}/bin/perl -V:installarchlib`
    installarchlib=`echo $installarchlib | sed -e "s;^%{l_prefix};;"`
    %{l_shtool} subst -e "s;/lib/perl;$installarchlib;g" Makefile

    #   perform installation procedure
    %{l_make} %{l_mflags} install \
        DESTDIR=$RPM_BUILD_ROOT AM_MAKEFLAGS="DESTDIR=$RPM_BUILD_ROOT"

    #   strip down installation hierarchy
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/contrib
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/doc
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/html
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/examples
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* 2>/dev/null || true

    #   finalize Perl module installation
    #   (but keep the manual pages)
    %{l_prefix}/bin/perl-openpkg epilog
    ( grep -v /man files
      echo "%{l_prefix}/man/man1/*.1"
    ) >files.new && mv files.new files

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

