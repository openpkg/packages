##
##  shiela.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2005 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2005 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2005 Cable & Wireless <http://www.cw.com/>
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
Name:         shiela
Summary:      Access Control and Logging Facility for CVS Repositories
URL:          http://www.ossp.org/pkg/tool/shiela/
Vendor:       Ralf S. Engelschall
Packager:     The OpenPKG Project
Distribution: OpenPKG
Class:        BASE
Group:        SCM
License:      GPL
Version:      1.1.5
Release:      20050112

#   list of sources
Source0:      ftp://ftp.ossp.org/pkg/tool/shiela/shiela-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, perl
PreReq:       OpenPKG, openpkg >= 20040130, perl, cvs, diffutils, xdelta, sharutils, MTA
AutoReq:      no
AutoReqProv:  no

%description
    OSSP shiela is an access control and logging facility for use
    with the Concurrent Versions System (CVS). It is intended to be
    hooked into CVS's processing through the $CVSROOT/CVSROOT/xxxinfo
    callbacks. This way OSSP shiela provides access control on a path
    and branch basis to particular repository users and user groups.
    Additionally, repository operations are monitored, accumulated
    and logged. The lookout of logging messages can be configured
    individually on a module path and branch basis and messages can
    be both saved to files and/or delivered by email.

%track
    prog shiela = {
        version   = %{version}
        url       = ftp://ftp.ossp.org/pkg/tool/shiela/
        regex     = shiela-(__VER__)\.tar\.gz
    }

%prep
    %setup -q

%build
    ./configure \
        --prefix=%{l_prefix} \
        --with-perl=%{l_prefix}/bin/perl \
        --with-cvs=%{l_prefix}/bin/cvs
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR=$RPM_BUILD_ROOT
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

