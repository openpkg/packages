##
##  scala.spec -- OpenPKG RPM Package Specification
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

#   package version
%define       V_opkg 2.8.0b1
%define       V_dist 2.8.0.Beta1-prerelease

#   package information
Name:         scala
Summary:      Scala Programming Language
URL:          http://www.scala-lang.org/
Vendor:       Martin Odersky et al.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      BSD
Version:      %{V_opkg}
Release:      20100206

#   list of sources
Source0:      http://www.scala-lang.org/downloads/distrib/files/scala-%{V_dist}.tgz
Source1:      scala.c
Patch0:       scala.patch

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823
AutoReq:      no
AutoReqProv:  no

%description
    Scala is a general purpose programming language, which is running on
    the JVM and which is designed to express common programming patterns
    in a concise, elegant, and type-safe way. It smoothly integrates
    features of object-oriented and functional languages. It is also
    fully interoperable with the Java.

%track
    prog scala = {
        version   = %{V_dist}
        url       = http://www.scala-lang.org/downloads
        regex     = scala-(__VER__)\.final\.(tgz|tar\.gz)
    }

%prep
    %setup -q -n scala-%{V_dist}
    %patch -p0

%build
    rm -f bin/*.bat
    cp %{SOURCE scala.c} .
    %{l_shtool} subst %{l_value -s -a} scala.c
    %{l_cc} %{l_cflags} %{l_ldflags} -o scala scala.c

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/scala \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1
    for prog in `find bin -type f -print | sed -e 's;^bin/;;' | grep -v '^scala$'`; do
        ( echo "#!/bin/sh"
          echo "PATH=\"%{l_prefix}/bin:\$PATH\"; export PATH"
          echo "exec %{l_prefix}/lib/scala/bin/$prog \${1+\"\$@\"}"
        ) >$RPM_BUILD_ROOT%{l_prefix}/bin/$prog
        chmod a+x $RPM_BUILD_ROOT%{l_prefix}/bin/$prog
    done
    %{l_shtool} install -c -s -m 755 \
        scala $RPM_BUILD_ROOT%{l_prefix}/bin/
    %{l_shtool} install -c -m 644 \
        man/man1/* $RPM_BUILD_ROOT%{l_prefix}/man/man1/
    cp -rp bin lib meta \
        $RPM_BUILD_ROOT%{l_prefix}/lib/scala/
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

