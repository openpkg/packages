##
##  ucblogo.spec -- OpenPKG RPM Package Specification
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
Name:         ucblogo
Summary:      Berkeley Logo interpreter
URL:          http://www.cs.berkeley.edu/~bh/
Vendor:       Brian Harvey
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      GPL
Version:      5.5
Release:      20061013

#   list of sources
Source0:      ftp://anarres.cs.berkeley.edu/pub/ucblogo/ucblogo-%{version}.tar.gz

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, emacs, x11, make
PreReq:       OpenPKG, openpkg >= 20040130, emacs, x11
AutoReq:      no
AutoReqProv:  no

%description
    Berkely Logo (ucblogo) is an interpreter for the Logo programming
    language. Logo is a computer programming language designed for use
    by learners, including children. This dialect of Logo features
    random-access arrays, variable number of inputs to user-defined
    procedures, various error handling improvements, comments and
    continuation lines, first-class instruction and expression
    templates, and macros.

%track
    prog ucblogo = {
        version   = %{version}
        url       = ftp://anarres.cs.berkeley.edu/pub/ucblogo/
        regex     = ucblogo-(__VER__)\.tar\.gz
    }

%prep
    %setup -q
    %{l_shtool} subst \
        -e 's;/logolib;/ucblogo;' \
        -e 's;/helpfiles;/share/ucblogo;' \
        -e 's;@MAKE@;%{l_make};' \
        -e 's;^\(.*cd \(emacs\|docs\).*\);#\1;' \
        -e 's; make-docs$;;' \
        makefile.in

%build
    #   configure the package
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags}" \
    MAKE="%{l_make}" \
    ./configure \
        --prefix=%{l_prefix} \
        --with-x

    %{l_shtool} subst -e "s;^LIBLOC.*=.*$;LIBLOC=%{l_prefix}/lib/;" makefile
    %{l_shtool} subst \
        -e "/texi2html/s;-expand tex;;" \
        -e "/texi2html/s;-split chapter;-split_chapter;" \
        docs/makefile
    mkdir -p docs/html
    %{l_make} %{l_mflags} logo

%install
    rm -rf $RPM_BUILD_ROOT

    %{l_shtool} subst -e "s;^prefix.*=.*$;prefix=$RPM_BUILD_ROOT%{l_prefix};" makefile
    %{l_shtool} subst -e "s;^LIBLOC.*=.*$;LIBLOC=$RPM_BUILD_ROOT%{l_prefix}/lib;" makefile
    %{l_make} install

    #   FIXME these files are a challenge for "rpmtool files"
    rm $RPM_BUILD_ROOT%{l_prefix}/lib/ucblogo/file\?
    rm $RPM_BUILD_ROOT%{l_prefix}/lib/ucblogo/\?rest

    #   determine installation file list
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

