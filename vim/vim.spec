##
##  vim.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2010 OpenPKG Foundation e.V. <http://openpkg.net/>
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

#   package versions
%define       V_vl  7.2
%define       V_vs  72
%define       V_pl  446

#   package information
Name:         vim
Summary:      The Vi (Improved) Text Editor
URL:          http://www.vim.org/
Vendor:       Bram Moolenaar et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        CORE
Group:        Editor
License:      Charityware
Version:      %{V_vl}.%{V_pl}
Release:      20100713

#   package options
%option       with_x11        no
%option       with_features   normal
%option       with_multibyte  no
%option       with_perl       no
%option       with_python     no
%option       with_tcl        no
%option       with_ruby       no

#   list of sources
Source0:      ftp://ftp.vim.org/pub/vim/unix/vim-%{V_vl}.tar.bz2
Source2:      rc.vim
Source3:      vimrc
Patch0:       vim.patch
Patch1:       ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.001-100.gz
Patch2:       ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.101-200.gz
Patch3:       ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.201-300.gz
Patch4:       ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.301-400.gz
Patch401:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.401
Patch402:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.402
Patch403:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.403
Patch404:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.404
Patch405:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.405
Patch406:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.406
Patch407:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.407
Patch408:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.408
Patch409:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.409
Patch410:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.410
Patch411:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.411
Patch412:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.412
Patch413:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.413
Patch414:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.414
Patch415:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.415
Patch416:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.416
Patch417:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.417
Patch418:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.418
Patch419:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.419
Patch420:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.420
Patch421:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.421
Patch422:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.422
Patch423:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.423
Patch424:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.424
Patch425:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.425
Patch426:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.426
Patch427:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.427
Patch428:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.428
Patch429:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.429
Patch430:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.430
Patch431:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.431
Patch432:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.432
Patch433:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.433
Patch434:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.434
Patch435:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.435
Patch436:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.436
Patch437:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.437
Patch438:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.438
Patch439:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.439
Patch440:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.440
Patch441:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.441
Patch442:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.442
Patch443:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.443
Patch444:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.444
Patch445:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.445
Patch446:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.446

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, ncurses
PreReq:       OpenPKG, openpkg >= 20100101, ncurses
%if "%{with_x11}" == "yes"
BuildPreReq:  X11, gtk
PreReq:       X11, gtk
%endif
%if "%{with_perl}" == "yes"
BuildPreReq:  perl
PreReq:       perl
%endif
%if "%{with_python}" == "yes"
BuildPreReq:  python
PreReq:       python
%endif
%if "%{with_tcl}" == "yes"
BuildPreReq:  tcl
PreReq:       tcl
%endif
%if "%{with_ruby}" == "yes"
BuildPreReq:  ruby
PreReq:       ruby
%endif

%description
    Vim (Vi Improved) is a text editor that is upwards compatible
    with the classical Unix Vi. It can be used to edit any ASCII
    text. It is especially useful for editing programs. Vim offers
    a lot of enhancements not available in the traditional Vi. For
    example, Vim has multi level undo, multi windows and buffers, syntax
    highlighting, command line editing, filename completion, on-line
    help, and visual selection.

%track
    prog vim = {
        version   = %{V_vl}
        url       = ftp://ftp.vim.org/pub/vim/unix/
        regex     = vim-(\d+.\d+)\.tar\.(gz|bz2)
    }
    prog vim:patchlevel = {
        version   = %{V_vl}.%{V_pl}
        url       = ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/
        regex     = (%{V_vl}\.\d+)
    }

%prep
    #   unpack base distribution parts
    %setup -q -c
    %patch -p0

    #   apply bundle patchsets
    for patchset in 001-100 101-200 201-300 301-400; do
        %{l_gzip} -d -c $RPM_SOURCE_DIR/%{V_vl}.$patchset.gz |\
        %{l_patch} -p0 -E -t -s >/dev/null 2>&1 || true
    done

    #   apply remaining single patches
    i=401
    while [ $i -le %{V_pl} ]; do
        cat $RPM_SOURCE_DIR/%{V_vl}.`echo $i | awk '{ printf("%03d", $0); }'` |\
        %{l_patch} -p0 -E -t -s >/dev/null 2>&1 || true
        i=`expr $i + 1`
    done

    #   adjust introduction text for OpenPKG branding
    %{l_shtool} subst \
        -e 's;Modified by;Packaged by;' \
        vim%{V_vs}/src/version.c

    #   adjust paths to global configuraton files
    %{l_shtool} subst \
        -e 's;^/\* \(#define SYS_VIMRC_FILE\).*$;\1 "%{l_prefix}/etc/vim/vimrc";' \
        -e 's;^/\* \(#define SYS_GVIMRC_FILE\).*$;\1 "%{l_prefix}/etc/vim/gvimrc";' \
        vim%{V_vs}/src/feature.h

%if "%{with_python}" == "yes"
    #   fix Python includes
    %{l_shtool} subst \
        -e 's;PYTHON_CFLAGS=.*$;PYTHON_CFLAGS="`python-config --includes`";' \
        vim%{V_vs}/src/auto/configure
%endif

%build
    #   configure package
    cd vim%{V_vs}/src
    CC="%{l_cc}" \
    CFLAGS="%{l_cflags -O}" \
    CPPFLAGS="%{l_cppflags}" \
    LDFLAGS="%{l_ldflags}" \
    GREP="grep" \
    ./configure \
        --prefix=%{l_prefix} \
        --mandir=%{l_prefix}/man \
        --with-global-runtime=%{l_prefix}/etc/vim \
        --with-modified-by='%{l_openpkg_release}' \
        --with-tlib=ncurses \
%if "%{with_x11}" == "yes"
        --with-x \
        --x-includes=`%{l_rc} --query x11_incdir` \
        --x-libraries=`%{l_rc} --query x11_libdir` \
        --enable-gui=gtk \
        --with-gtk-prefix=%{l_prefix} \
        --disable-gtktest \
        --without-gnome \
%else
        --without-x \
        --disable-gui \
%endif
%if "%{with_features}" == "huge"
        --with-features=huge \
%else
%if "%{with_features}" == "big"
        --with-features=big \
%else
%if "%{with_features}" == "small"
        --with-features=small \
%else
        --with-features=normal \
%endif
%endif
%endif
%if "%{with_multibyte}" == "yes"
        --enable-multibyte \
%endif
%if "%{with_perl}" == "yes"
        --enable-perlinterp \
%endif
%if "%{with_python}" == "yes"
        --enable-pythoninterp \
        --with-python-config-dir=%{l_prefix}/lib/python/config \
%endif
%if "%{with_tcl}" == "yes"
        --enable-tclinterp \
%endif
%if "%{with_ruby}" == "yes"
        --enable-rubyinterp \
%endif
        --disable-nls
    %{l_shtool} subst \
        -e 's;^\(VIMRTDIR[^=]*=\).*;\1;' \
        Makefile

    #   build package
    %{l_make} %{l_mflags -O}

%install
    #   perform package installation procedure
    rm -rf $RPM_BUILD_ROOT
    ( cd vim%{V_vs}/src
      %{l_make} %{l_mflags} install \
          prefix=$RPM_BUILD_ROOT%{l_prefix} \
          MANDIR=$RPM_BUILD_ROOT%{l_prefix}/man
    ) || exit $?

    #   strip down installation hierarchy
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/vim >/dev/null 2>&1 || true
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/xxd
    rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man1/xxd.1
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/vim/tools
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/share/vim/macros

    #   add links for program runtime variants
    for link in vi ex rview rvim view vimdiff; do
        rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/$link
        ln $RPM_BUILD_ROOT%{l_prefix}/bin/vim \
           $RPM_BUILD_ROOT%{l_prefix}/bin/$link
        rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man1/$link.1
        ln $RPM_BUILD_ROOT%{l_prefix}/man/man1/vim.1 \
           $RPM_BUILD_ROOT%{l_prefix}/man/man1/$link.1
    done

    #   install run-command script
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE rc.vim} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    #   install default configuration
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/vim
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE vimrc} $RPM_BUILD_ROOT%{l_prefix}/etc/vim/

    #   determine installation files
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT \
        %{l_files_std} \
        '%config %{l_prefix}/etc/vim/vimrc'

%files -f files

%clean

