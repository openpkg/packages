##
##  logsurfer.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2023 OpenPKG Project <http://openpkg.org/>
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
Name:         logsurfer
Summary:      Real-Time Logfile Parsing Tool
URL:          http://www.crypt.gen.nz/logsurfer/
Vendor:       Wolfgang Ley, Uwe Ellermann, Kerry Thompson
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        PLUS
Group:        Logfile
License:      MIT
Version:      1.8
Release:      20190928

#   list of sources
Source0:      http://www.crypt.gen.nz/logsurfer/logsurfer-%{version}.tar.gz
Source1:      logsurfer.conf
Patch0:       logsurfer.patch

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101

%description
    Logsurfer is a program for monitoring system logs in real-time,
    and reporting on the occurrence of events. Logsurfer is capable of
    grouping related log entries together -– for instance, when a
    system boots, it usually creates a high number of log messages.

%track
    prog logsurfer = {
        version   = %{version}
        url       = http://www.crypt.gen.nz/logsurfer/
        regex     = logsurfer-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O} -Wno-pointer-to-int-cast -Wno-int-to-pointer-cast" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-etcdir=%{l_prefix}/etc/logsurfer
    %{l_make} %{l_mflags -O}

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/etc/logsurfer \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man4
    %{l_shtool} install -c -s -m 755 \
        src/logsurfer $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        man/logsurfer.1 $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    %{l_shtool} install -c -m 644 \
        man/logsurfer.conf.4 $RPM_BUILD_ROOT%{l_prefix}/man/man4/
    %{l_shtool} install -c -m 644 %{l_value -s -a} \
        %{SOURCE logsurfer.conf} $RPM_BUILD_ROOT%{l_prefix}/etc/logsurfer/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/logsurfer/logsurfer.conf'

%files -f files

%clean

