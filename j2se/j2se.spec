##
##  j2se.spec -- OpenPKG RPM Specification
##  Copyright (c) 2000-2002 Cable & Wireless Deutschland GmbH
##  Copyright (c) 2000-2002 Ralf S. Engelschall <rse@engelschall.com>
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
%define       V_sunjava 1_4_1
%define       V_filesys 1.4.1
%define       V_openpkg 1.4.1.00

#   package information
Name:         j2se
Summary:      Java 2 Platform, Standard Edition (J2SE)
URL:          http://java.sun.com/j2se/
Vendor:       Sun Microsystems, Inc.
Packager:     The OpenPKG Project
Distribution: OpenPKG [PRIV]
Group:        Language
License:      Commercial
Version:      %{V_openpkg}
Release:      20020925

#   list of sources
Source0:      j2sdk-%{V_sunjava}-linux-i586.bin
Source1:      j2sdk-%{V_sunjava}-solaris-sparc.sh
Source2:      j2sdk-%{V_sunjava}-solaris-sparcv9.sh
Source3:      rc.j2se

#   build information
Prefix:       %{l_prefix}
BuildRoot:    %{l_buildroot}
BuildPreReq:  OpenPKG, openpkg >= 20020714
PreReq:       OpenPKG, openpkg >= 20020714
AutoReq:      no
AutoReqProv:  no
Provides:     JDK

%description
    The premier solution for rapidly developing and deploying
    mission-critical, enterprise applications, J2SE provides the
    essential compiler, tools, runtimes, and APIs for writing,
    deploying, and running applets and applications in the Java
    programming language.

%prep
    %setup -q -c j2se -T

%build

%install
    rm -rf $RPM_BUILD_ROOT

    #   vendor source selection
    pkgfile=""
    suppfile=""
    pkgdir=%{V_filesys}
    case "%{l_target}" in
        ix86-linux2.[2-5]* | ix86-freebsd4* )
            pkgfile="j2sdk-%{V_sunjava}-linux-i586.bin"
            pkgdir="j2sdk%{V_filesys}"
            ;;
        sparc64-solaris2.[6-9]*)
            pkgfile="j2sdk-%{V_sunjava}-solaris-sparc.sh"
            suppfile="j2sdk-%{V_sunjava}-solaris-sparcv9.sh"
            pkgdir="j2sdk%{V_filesys}"
            ;;
    esac
    if [ ".$pkgfile" = . ]; then
        echo "Sorry, unsupported architecture '%{l_target}'" 1>&2
        exit 1
    fi

    #   create installation tree
    %{l_shtool} mkdir -f -p -m 755 \
        $RPM_BUILD_ROOT%{l_prefix}/bin \
        $RPM_BUILD_ROOT%{l_prefix}/lib \
        $RPM_BUILD_ROOT%{l_prefix}/include \
        $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d \
        $RPM_BUILD_ROOT%{l_prefix}/libexec \
        $RPM_BUILD_ROOT%{l_prefix}/man/man1 \
        $RPM_BUILD_ROOT%{l_prefix}/share/j2se/doc \
        $RPM_BUILD_ROOT%{l_prefix}/jre/bin \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/applet \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/ext \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/security \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/fonts \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/images/cursors \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/audio \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/zi/Africa \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/zi/America/Indiana \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/zi/America/North_Dakota \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/zi/America/Kentucky \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/zi/Antarctica \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/zi/Asia \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/zi/Atlantic \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/zi/Australia \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/zi/Etc \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/zi/Europe \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/zi/Indian \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/zi/Pacific \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/cmm \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/im \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/locale/de/LC_MESSAGES \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/locale/es/LC_MESSAGES \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/locale/fr/LC_MESSAGES \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/locale/it/LC_MESSAGES \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/locale/ja/LC_MESSAGES \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/locale/ko/LC_MESSAGES \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/locale/ko.UTF-8/LC_MESSAGES \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/locale/sv/LC_MESSAGES \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/locale/zh/LC_MESSAGES \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/locale/zh.GBK/LC_MESSAGES \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/locale/zh_TW/LC_MESSAGES \
        $RPM_BUILD_ROOT%{l_prefix}/jre/lib/locale/zh_TW.BIG5/LC_MESSAGES

    case "%{l_target}" in
        ix86-linux2.[2-5]* | ix86-freebsd4* )
            %{l_shtool} mkdir -f -p -m 755 \
                $RPM_BUILD_ROOT%{l_prefix}/include/linux \
                $RPM_BUILD_ROOT%{l_prefix}/jre/lib/i386/native_threads \
                $RPM_BUILD_ROOT%{l_prefix}/jre/lib/i386/server \
                $RPM_BUILD_ROOT%{l_prefix}/jre/lib/i386/client
            ;;
        sparc64-solaris2.[6-9]*)
            %{l_shtool} mkdir -f -p -m 755 \
                $RPM_BUILD_ROOT%{l_prefix}/bin/sparcv9 \
                $RPM_BUILD_ROOT%{l_prefix}/include/solaris \
                $RPM_BUILD_ROOT%{l_prefix}/jre/bin/sparcv9 \
                $RPM_BUILD_ROOT%{l_prefix}/jre/lib/sparc/native_threads \
                $RPM_BUILD_ROOT%{l_prefix}/jre/lib/sparc/server \
                $RPM_BUILD_ROOT%{l_prefix}/jre/lib/sparc/client \
                $RPM_BUILD_ROOT%{l_prefix}/jre/lib/sparc/motif21 \
                $RPM_BUILD_ROOT%{l_prefix}/jre/lib/sparc/headless \
                $RPM_BUILD_ROOT%{l_prefix}/jre/lib/sparcv9/native_threads \
                $RPM_BUILD_ROOT%{l_prefix}/jre/lib/sparcv9/server \
                $RPM_BUILD_ROOT%{l_prefix}/jre/lib/sparcv9/motif21 \
                $RPM_BUILD_ROOT%{l_prefix}/jre/lib/sparcv9/headless
            ;;
    esac

    #   unpack vendor distribution
    (   umask 022
        cd $RPM_BUILD_ROOT%{l_prefix}/libexec
        echo "yes" | sh $RPM_SOURCE_DIR/$pkgfile \
            >$RPM_BUILD_ROOT%{l_prefix}/share/j2se/doc/COPYING.32
        case "%{l_target}" in
            sparc64-solaris2.[6-9]*)
                echo "yes" | sh $RPM_SOURCE_DIR/$suppfile \
                    >$RPM_BUILD_ROOT%{l_prefix}/share/j2se/doc/COPYING.64
                ;;
        esac
        mv $pkgdir j2se
    )

    #   cleanup vendor distribution
    (   cd $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/bin
        find . -type f -print | xargs chmod u+w
        cd $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/jre/bin
        find . -type f -print | xargs chmod u+w
        case "%{l_target}" in
            sparc64-solaris2.[6-9]*)
                cd $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/bin/sparcv9
                find . -type f -print | xargs chmod u+w
                cd $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/jre/bin/sparcv9
                find . -type f -print | xargs chmod u+w
                ;;
        esac
    )

    #   optionally brand ELF binaries (FreeBSD only)
    case "%{l_target}" in
        ix86-freebsd4* )
            brandelf -t Linux \
                `find $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/bin/ -type f -print` \
                >/dev/null 2>&1 || true
            brandelf -t Linux \
                `find $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/jre/bin/ -type f -print` \
                >/dev/null 2>&1 || true
            ;;
    esac

    #   strip installation area
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/demo 2>/dev/null || true

    #   reduce man pages to essential ones and move to final location
    cp $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/man/*man1/* \
       $RPM_BUILD_ROOT%{l_prefix}/man/man1
    rm -rf $RPM_BUILD_ROOT%{l_prefix}/libexec/j2se/man 2>/dev/null || true

    #   activate binaries
    ( cd $RPM_BUILD_ROOT%{l_prefix}/bin
      for bin in appletviewer extcheck idlj jar jarsigner java \
          java-rmi.cgi javac javadoc javah javap jdb keytool native2ascii \
          orbd policytool rmic rmid rmiregistry serialver servertool \
          tnameserv; do
          ln -s ../libexec/j2se/bin/$bin .
      done
      ( echo "#!/bin/sh"
        echo "exec %{l_prefix}/libexec/j2se/bin/realpath \"\$@\""
      ) >realpath
      chmod 755 realpath
    )

    #   install run-command script
    %{l_shtool} install -c -m 755 -e 's;@l_prefix@;%{l_prefix};g' \
        %{SOURCE rc.j2se} $RPM_BUILD_ROOT%{l_prefix}/etc/rc.d/

    %{l_rpmtool} files -v -ofiles -r$RPM_BUILD_ROOT %{l_files_std}

%files -f files

%clean
    rm -rf $RPM_BUILD_ROOT

