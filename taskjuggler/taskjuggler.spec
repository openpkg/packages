##
##  taskjuggler.spec -- OpenPKG RPM Package Specification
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

#   package information
Name:         taskjuggler
Summary:      Project Management Tool
URL:          http://www.taskjuggler.org/
Vendor:       Chris Schlaeger
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Calendar
License:      GPL
Version:      2.1.1
Release:      20071008

#   list of sources
Source0:      http://www.taskjuggler.org/download/taskjuggler-%{version}.tar.bz2
Patch0:       taskjuggler.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, qt, qt::with_threads = yes
PreReq:       OpenPKG, openpkg >= 20040130, qt, qt::with_threads = yes
PreReq:       perl, perl-util, perl-xml, perl-time, perl-gfx, poster
AutoReq:      no
AutoReqProv:  no

%description
    Taskjuggler is a project management tool which reads an input
    XML file containing project information such as tasks and their
    dependencies. While parsing the project information, Taskjuggler
    not only honors the task interependencies, but takes resource
    constraints into account as well. Using powerful filtering and
    reporting algorithms, the project manager can use Taskjuggler to
    create task lists, resource usage tables, status reports, project
    calendars and project accounting statements. Taskjuggler's generates
    output in both Postscript format and HTML format for print and
    online display, respectively.

%track
    prog taskjuggler = {
        version   = %{version}
        url       = http://www.taskjuggler.org/download/
        regex     = taskjuggler-(\d+\.\d+\.\d+)\.tar\.bz2
    }

%prep
    %setup -q
    %patch -p0
    %{l_shtool} subst \
        -e "s;#!/usr/bin/perl;#!%{l_prefix}/bin/perl;" \
        tjx2gantt/tjx2gantt

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    LIBS="`%{l_prefix}/bin/pkg-config qt-mt --libs --static`" \
    ./configure \
        --prefix=%{l_prefix} \
        --disable-shared \
        --enable-static \
        --with-qt-dir=%{l_prefix} \
        --with-qt-includes=%{l_prefix}/include/qt \
        --with-qt-libraries=%{l_prefix}/lib \
        --with-kde-support=no
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_make} %{l_mflags} install DESTDIR="$RPM_BUILD_ROOT"
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

