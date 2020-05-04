##
##  scala-dotty.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2020 OpenPKG Project <http://openpkg.org/>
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
%define       V_opkg 0.24.0rc1
%define       V_dist 0.24.0-RC1

#   package information
Name:         scala-dotty
Summary:      Research Language Becoming Scala 3
URL:          http://dotty.epfl.ch/
Vendor:       LAMP EPFL
Packager:     OpenPKG Project
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      BSD
Version:      %{V_opkg}
Release:      20200504

#   list of sources
Source0:      https://github.com/lampepfl/dotty/releases/download/%{V_dist}/dotty-%{V_dist}.tar.gz

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20160101
PreReq:       OpenPKG, openpkg >= 20160101, java, JAVA-JDK

%description
    Dotty is the project name for compiler technologies that are
    considered for inclusion in Scala 3. Scala has pioneered the fusion
    of object-oriented and functional programming in a typed setting.
    Scala 3 will be a big step towards realizing the full potential of
    these ideas.

%track
    prog scala-dotty = {
        version   = %{version}
        url       = https://github.com/lampepfl/dotty/releases/
        regex     = (\d+\.\d+\.\d+)\.tar\.gz
    }

%prep
    %setup -q -n dotty-%{V_dist}

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib/scala-dotty
    cp -rp VERSION bin lib \
        $RPM_BUILD_ROOT%{l_prefix}/lib/scala-dotty/
    chmod a+x $RPM_BUILD_ROOT%{l_prefix}/lib/scala-dotty/bin/*
    for prog in `find bin -name "dot*" -type f -print | sed -e 's;^bin/;;'`; do
        (   echo "#!/bin/sh"
            echo "eval \`%{l_prefix}/bin/java-toolkit -e\`"
            echo "PROG_HOME=\"%{l_prefix}/lib/scala-dotty\"; export PROG_HOME"
            echo "PATH=\"%{l_prefix}/lib/scala-dotty/bin:%{l_prefix}/bin:\$PATH\"; export PATH"
            echo "exec %{l_prefix}/lib/scala-dotty/bin/$prog \${1+\"\$@\"}"
        ) >$RPM_BUILD_ROOT%{l_prefix}/bin/$prog
        chmod a+x $RPM_BUILD_ROOT%{l_prefix}/bin/$prog
    done
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

