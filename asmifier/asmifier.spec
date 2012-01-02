##
##  asmifier.spec -- OpenPKG RPM Package Specification
##  Copyright (c) 2000-2012 OpenPKG Foundation e.V. <http://openpkg.net/>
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
%define       V_opkg 4.0rc2
%define       V_dist 4.0_RC2

#   package information
Name:         asmifier
Summary:      Java Bytecode Disassembler
URL:          http://forge.ow2.org/projects/asm/
Vendor:       INRIA, France Telecom
Packager:     OpenPKG Foundation e.V.
Distribution: OpenPKG Community
Class:        EVAL
Group:        Compiler
License:      MIT-style
Version:      %{V_dist}
Release:      20110912

#   list of sources
Source0:      http://download.forge.objectweb.org/asm/asm-%{V_dist}-bin.zip
Source1:      asmifier.sh

#   build information
BuildPreReq:  OpenPKG, openpkg >= 20100101, infozip
PreReq:       OpenPKG, openpkg >= 20100101, java, JAVA-JDK

%description
    ASMifier is a small command-line tool for disassembling Java
    bytecode based on ASM's ASMifierClassVisitor class.

%track
    prog asmifier = {
        version   = %{version}
        url       = http://forge.ow2.org/project/showfiles.php?group_id=23&release_id=3334
        regex     = asm-(__VER__)-bin\.zip
    }

%prep
    %setup -q -T -c
    unzip -q -x %{SOURCE0}

%build

%install
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/asmifier
    %{l_shtool} install -c -m 755 %{l_value -s -a} \
        %{SOURCE asmifier.sh} \
        $RPM_BUILD_ROOT%{l_prefix}/bin/asmifier
    %{l_shtool} install -c -m 644 \
        asm-*/lib/all/asm-all-*.jar \
        $RPM_BUILD_ROOT%{l_prefix}/libexec/asmifier/asm-all.jar
    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean

