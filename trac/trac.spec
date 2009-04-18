##
##  trac.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2009 OpenPKG Foundation e.V. <http://openpkg.net/>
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

#   FIXME: rse: no daemon support and inital setup support (see INSTALL document of Trac)

#   package information
Name:         trac
Summary:      Issue and Version Control Tracking System
URL:          http://trac.edgewall.org/
Vendor:       Edgewall
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        SCM
License:      GPL
Version:      0.11.4
Release:      20090401

#   list of sources
Source0:      http://ftp.edgewall.com/pub/trac/Trac-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  python, python-www, python-db, python-db::with_sqlite = yes
PreReq:       python, python-www, python-db, python-db::with_sqlite = yes
AutoReq:      no
AutoReqProv:  no

%description
    Trac is an enhanced wiki and issue tracking system for software
    development projects. Trac uses a minimalistic approach to web-based
    software project management. Trac provides an interface to VCS, an
    integrated Wiki and convenient reporting facilities. Trac allows
    wiki markup in issue descriptions and commit messages, creating
    links and seamless references between bugs, tasks, changesets, files
    and wiki pages. A timeline shows all project events in order, making
    the acquisition of an overview of the project and tracking progress
    very easy.

%track
    prog trac = {
        version   = %{version}
        url       = http://trac.edgewall.org/wiki/TracDownload
        regex     = trac-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n Trac-%{version}

%build

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_prefix}/bin/python setup.py install \
        --root=$RPM_BUILD_ROOT \
        --prefix=%{l_prefix}
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

