##
##  asymptote.spec -- OpenPKG RPM Package Specification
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
Name:         asymptote
Summary:      Vector Graphics Programming Language
URL:          http://asymptote.sourceforge.net/
Vendor:       A. Hammerlindl, J. Bowman, T. Prince
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Diagram
License:      GPL
Version:      1.37
Release:      20071128

#   list of sources
Source0:      http://switch.dl.sourceforge.net/asymptote/asymptote-%{version}.src.tgz
Patch0:       asymptote.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20040130, make, gcc, gcc::with_cxx = yes
PreReq:       OpenPKG, openpkg >= 20040130, tetex
BuildPreReq:  gc, gsl, ncurses, readline
PreReq:       gc, gsl, ncurses, readline
AutoReq:      no
AutoReqProv:  no

%description
    Asymptote is a powerful descriptive vector graphics language that
    provides a natural coordinate-based framework for technical drawing.
    Labels and equations are typeset with LaTeX, for high-quality
    PostScript output.

%track
    prog asymptote = {
        version   = %{version}
        url       = http://prdownloads.sourceforge.net/asymptote/
        regex     = asymptote-(\d+\.\d+(\.\d+)*)\.src\.tgz
    }

%prep
    %setup -q
    %patch -p0

%build
    CC="%{l_cc}" \
    CXX="%{l_cxx}" \
    CFLAGS="%{l_cflags -O}" \
    CXXFLAGS="%{l_cxxflags -O}" \
    CPPFLAGS="%{l_cppflags gc}" \
    LDFLAGS="%{l_ldflags}" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --with-latex=%{l_prefix}/share/texmf \
        --enable-gc=system
    %{l_make} %{l_mflags -O}

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    %{l_make} %{l_mflags} install \
        SHELL=%{l_bash} \
        prefix=$RPM_BUILD_ROOT%{l_prefix} \
        exec_prefix=$RPM_BUILD_ROOT%{l_prefix} \
        mandir=$RPM_BUILD_ROOT%{l_prefix}/man \
        latexdir=$RPM_BUILD_ROOT%{l_prefix}/share/texmf \
        docdir=$RPM_BUILD_ROOT%{l_prefix}/share/doc/asymptote
    mv  $RPM_BUILD_ROOT%{l_prefix}/man/man1/xasy.1x \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1/xasy.1
    mv  $RPM_BUILD_ROOT%{l_prefix}/share/doc/asymptote \
        $RPM_BUILD_ROOT%{l_prefix}/share/asymptote/doc
    rmdir $RPM_BUILD_ROOT%{l_prefix}/share/doc
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/* >/dev/null 2>&1 || true
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%doc %{l_prefix}/share/asymptote/doc/*'

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

