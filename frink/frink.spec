##
##  frink.spec -- OpenPKG RPM Package Specification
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
Name:         frink
Summary:      Practical Calculations Engine
URL:          http://futureboy.us/frinkdocs/
Vendor:       Alan Eliasen.
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Language
License:      Freely Usable
Version:      20071128
Release:      20071128

#   package options
%option       with_gcj  no

#   list of sources
Source0:      ftp://ftp.openpkg.org/sources/CPY/VERSIONED/frink/frink-%{version}.jar
Source1:      frink.sh

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20060823
PreReq:       OpenPKG, openpkg >= 20060823
BuildPreReq:  java, JAVA-JDK
PreReq:       java, JAVA-JDK
%if "%{with_gcj}" == "yes"
BuildPreReq:  gcc, gcc::with_java = yes
%endif
AutoReq:      no
AutoReqProv:  no

%description
    Frink is a practical calculating tool and programming language
    designed to help to better understand the world, to get calculations
    right without getting bogged down in the mechanics, and to make
    a tool that's really useful in the real world. It tracks units
    of measure (feet, meters, kilograms, watts, etc.) through all
    calculations, allowing you to make physical calculations easily, to
    mix units of measure transparently, and ensures that the answers
    come out right.

%track
    prog frink = {
        version   = %{version}
        url       = ftp://ftp.openpkg.org/sources/CPY/VERSIONED/frink/
        regex     = frink-(__VER__)\.jar
    }

%prep
    %setup -q -T -c

%build
%if "%{with_gcj}" == "yes"
    gcj -O2 -fomit-frame-pointer \
        --main=frink.parser.Frink \
        -o frink.exe %{SOURCE frink-%{version}.jar}
%endif

%install
    rm -rf $RPM_BUILD_ROOT
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/frink
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE frink.sh} $RPM_BUILD_ROOT%{l_prefix}/bin/frink
    %{l_shtool} install -c -m 644 \
        %{SOURCE frink-%{version}.jar} $RPM_BUILD_ROOT%{l_prefix}/libexec/frink/frink.jar
%if "%{with_gcj}" == "yes"
    %{l_shtool} install -c -s -m 755 \
        frink.exe $RPM_BUILD_ROOT%{l_prefix}/libexec/frink/
%endif
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

