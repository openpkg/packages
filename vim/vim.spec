##
##  vim.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2003 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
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
%define       V_vl  6.1
%define       V_vs  61
%define       V_pl  392

#   package information
Name:         vim
Summary:      The Vi (Improved) Text Editor
URL:          http://www.vim.org/
Vendor:       Bram Moolenaar et al.
Packager:     The OpenPKG Project
Distribution: OpenPKG [CORE]
Group:        Editor
License:      Charityware
Version:      %{V_vl}.%{V_pl}
Release:      20030315

#   package options
%option       with_x11        no
%option       with_features   normal
%option       with_multibyte  no
%option       with_perl       no
%option       with_python     no

#   list of sources
Source0:      ftp://ftp.vim.org/pub/vim/unix/vim-%{V_vl}-src1.tar.gz
Source1:      ftp://ftp.vim.org/pub/vim/unix/vim-%{V_vl}-src2.tar.gz
Source2:      ftp://ftp.vim.org/pub/vim/unix/vim-%{V_vl}-rt1.tar.gz
Source3:      ftp://ftp.vim.org/pub/vim/unix/vim-%{V_vl}-rt2.tar.gz
Source4:      rc.vim
Patch1:       ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.1-100.gz
Patch2:       ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.101-200.gz
Patch3:       ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.201-300.gz
Patch301:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.301
Patch302:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.302
Patch303:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.303
Patch304:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.304
Patch305:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.305
Patch306:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.306
Patch307:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.307
Patch308:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.308
Patch309:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.309
Patch310:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.310
Patch311:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.311
Patch312:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.312
Patch313:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.313
Patch314:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.314
Patch315:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.315
Patch316:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.316
Patch317:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.317
Patch318:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.318
Patch319:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.319
Patch320:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.320
Patch321:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.321
Patch323:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.322
Patch323:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.323
Patch324:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.324
Patch325:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.325
Patch326:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.326
Patch327:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.327
Patch328:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.328
Patch329:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.329
Patch330:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.330
Patch331:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.331
Patch332:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.332
Patch333:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.333
Patch334:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.334
Patch335:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.335
Patch336:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.336
Patch337:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.337
Patch338:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.338
Patch339:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.339
Patch340:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.340
Patch341:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.341
Patch342:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.342
Patch343:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.343
Patch344:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.344
Patch345:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.345
Patch346:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.346
Patch347:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.347
Patch348:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.348
Patch349:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.349
Patch350:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.350
Patch351:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.351
Patch352:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.352
Patch353:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.353
Patch354:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.354
Patch355:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.355
Patch356:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.356
Patch357:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.357
Patch358:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.358
Patch359:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.359
Patch360:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.360
Patch361:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.361
Patch362:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.362
Patch363:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.363
Patch364:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.364
Patch365:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.365
Patch366:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.366
Patch367:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.367
Patch368:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.368
Patch369:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.369
Patch370:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.370
Patch371:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.371
Patch372:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.372
Patch373:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.373
Patch374:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.374
Patch375:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.375
Patch376:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.376
Patch377:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.377
Patch378:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.378
Patch379:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.379
Patch380:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.380
Patch381:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.381
Patch382:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.382
Patch383:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.383
Patch384:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.384
Patch385:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.385
Patch386:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.386
Patch387:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.387
Patch388:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.388
Patch389:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.389
Patch390:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.390
Patch391:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.391
Patch392:     ftp://ftp.vim.org/pub/vim/patches/%{V_vl}.392

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20030103
PreReq:       OpenPKG, openpkg >= 20030103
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
AutoReq:      no
AutoReqProv:  no

%description
    Vim (Vi Improved) is a text editor that is upwards compatible with the
    classical Unix Vi. It can be used to edit any ASCII text. It is especially
    useful for editing programs. Vim offers a lot of enhancements not
    available in the traditional Vi. For example, Vim has multi level undo,
    multi windows and buffers, syntax highlighting, com- mand line editing,
    filename completion, on-line help, and visual selection.

%prep
    %setup0 -q -c
    %setup1 -q -T -D -a 1
    %setup2 -q -T -D -a 2
    %setup3 -q -T -D -a 3
    %{l_gzip} -d -c $RPM_SOURCE_DIR/%{V_vl}.1-100.gz |\
        %{l_patch} -p0 -E -t -s >/dev/null 2>&1 || true
    %{l_gzip} -d -c $RPM_SOURCE_DIR/%{V_vl}.101-200.gz |\
        %{l_patch} -p0 -E -t -s >/dev/null 2>&1 || true
    %{l_gzip} -d -c $RPM_SOURCE_DIR/%{V_vl}.201-300.gz |\
        %{l_patch} -p0 -E -t -s >/dev/null 2>&1 || true
    i=301
    while [ $i -le %{V_pl} ]; do
        cat $RPM_SOURCE_DIR/%{V_vl}.`echo $i | awk '{ printf("%03d", $0); }'` |\
        %{l_patch} -p0 -E -t -s >/dev/null 2>&1 || true
        i=`expr $i + 1`
    done

%build
    ( cd vim%{V_vs}/src
      CC="%{l_cc}" \
      CFLAGS="%{l_cflags -O}" \
      CPPFLAGS="%{l_cppflags}" \
      LDFLAGS="%{l_ldflags}" \
      ./configure \
          --prefix=%{l_prefix} \
          --with-tlib=termcap \
%if "%{with_x11}" == "yes"
          --with-x \
          --x-includes=`%{l_prefix}/etc/rc --query x11_incdir` \
          --x-libraries=`%{l_prefix}/etc/rc --query x11_libdir` \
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
           --enable-perlinterp=%{l_prefix}/bin/perl \
%endif
%if "%{with_python}" == "yes"
           --enable-pythoninterp=%{l_prefix}/bin/python \
%endif
          --disable-nls
      %{l_make} %{l_mflags -O}
    )

%install
    ( cd vim%{V_vs}/src
      rm -rf $RPM_BUILD_ROOT
      %{l_make} %{l_mflags} install \
          prefix=$RPM_BUILD_ROOT%{l_prefix}
    )
    strip $RPM_BUILD_ROOT%{l_prefix}/bin/vim
    rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/xxd
    rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man1/xxd.1
    for link in vi ex rview rvim view; do
        rm -f $RPM_BUILD_ROOT%{l_prefix}/bin/$link
        ln $RPM_BUILD_ROOT%{l_prefix}/bin/vim \
           $RPM_BUILD_ROOT%{l_prefix}/bin/$link
        rm -f $RPM_BUILD_ROOT%{l_prefix}/man/man1/$link.1
        ln $RPM_BUILD_ROOT%{l_prefix}/man/man1/vim.1 \
           $RPM_BUILD_ROOT%{l_prefix}/man/man1/$link.1
    done
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d
    %{l_shtool} install -c -m 755 -e 's;@l_prefix@;%{l_prefix};g' \
        %{SOURCE rc.vim} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

