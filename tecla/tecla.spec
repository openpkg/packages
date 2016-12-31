##
##  tecla.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2017 OpenPKG Foundation e.V. <http://openpkg.net/>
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
Name:         tecla
Summary:      Command-Line Editing Library
URL:          http://www.astro.caltech.edu/~mcs/tecla/
Vendor:       Martin Shepherd
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Terminal
License:      X11/MIT
Version:      1.6.3
Release:      20141115

#   list of sources
Source0:      http://www.astro.caltech.edu/~mcs/tecla/libtecla-%{version}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101

%description
    The Tecla library provides programs with interactive command line
    editing facilities, similar to those of the UNIX tcsh shell. In
    addition to simple command-line editing, it supports recall of
    previously entered command lines, TAB completion of file names
    or other tokens, and in-line wild-card expansion of filenames.
    The internal functions which perform file-name completion and
    wild-card expansion are also available externally for optional use
    by programs.

%track
    prog tecla = {
        version   = %{version}
        url       = http://www.astro.caltech.edu/~mcs/tecla/
        regex     = tecla-(__VER__)\.tar\.gz
    }

%prep
    %setup -q -n libtecla

%build
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man
    %{l_make} %{l_mflags}

%install
    %{l_make} %{l_mflags} install \
       prefix=$RPM_BUILD_ROOT%{l_prefix} \
       exec_prefix=$RPM_BUILD_ROOT%{l_prefix} \
       MANDIR=$RPM_BUILD_ROOT%{l_prefix}/man
    rm -f $RPM_BUILD_ROOT%{l_prefix}/lib/*.so*
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

