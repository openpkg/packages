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
%define       V_pl  402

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
Release:      20100319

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
Patch301:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.301
Patch302:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.302
Patch303:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.303
Patch304:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.304
Patch305:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.305
Patch306:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.306
Patch307:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.307
Patch308:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.308
Patch309:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.309
Patch310:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.310
Patch311:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.311
Patch312:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.312
Patch313:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.313
Patch314:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.314
Patch315:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.315
Patch316:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.316
Patch317:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.317
Patch318:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.318
Patch319:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.319
Patch320:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.320
Patch321:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.321
Patch322:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.322
Patch323:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.323
Patch324:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.324
Patch325:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.325
Patch326:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.326
Patch327:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.327
Patch328:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.328
Patch329:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.329
Patch330:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.330
Patch331:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.331
Patch332:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.332
Patch333:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.333
Patch334:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.334
Patch335:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.335
Patch336:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.336
Patch337:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.337
Patch338:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.338
Patch339:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.339
Patch340:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.340
Patch341:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.341
Patch342:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.342
Patch343:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.343
Patch344:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.344
Patch345:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.345
Patch346:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.346
Patch347:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.347
Patch348:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.348
Patch349:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.349
Patch350:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.350
Patch351:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.351
Patch352:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.352
Patch353:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.353
Patch354:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.354
Patch355:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.355
Patch356:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.356
Patch357:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.357
Patch358:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.358
Patch359:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.359
Patch360:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.360
Patch361:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.361
Patch362:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.362
Patch363:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.363
Patch364:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.364
Patch365:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.365
Patch366:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.366
Patch367:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.367
Patch368:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.368
Patch369:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.369
Patch370:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.370
Patch371:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.371
Patch372:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.372
Patch373:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.373
Patch374:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.374
Patch375:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.375
Patch376:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.376
Patch377:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.377
Patch378:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.378
Patch379:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.379
Patch380:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.380
Patch381:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.381
Patch382:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.382
Patch383:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.383
Patch384:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.384
Patch385:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.385
Patch386:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.386
Patch387:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.387
Patch388:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.388
Patch389:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.389
Patch390:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.390
Patch391:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.391
Patch392:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.392
Patch393:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.393
Patch394:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.394
Patch395:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.395
Patch396:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.396
Patch397:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.397
Patch398:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.398
Patch399:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.399
Patch400:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.400
Patch401:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.401
Patch402:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}/%{V_vl}.402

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
    for patchset in 001-100 101-200 201-300; do
        %{l_gzip} -d -c $RPM_SOURCE_DIR/%{V_vl}.$patchset.gz |\
        %{l_patch} -p0 -E -t -s >/dev/null 2>&1 || true
    done

    #   apply remaining single patches
    i=301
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

