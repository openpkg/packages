#!@l_prefix@/lib/openpkg/bash
##
##  openpkg -- OpenPKG Tool Chain
##  Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>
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
##  openpkg.sh: Execution Frontend (Language: Bourne-Shell)
##

##
##  command line parsing
##

#   option defaults
opt_prefix=""
opt_tools=""
opt_version=no
opt_help=no

#   iterate over argument line
for opt
do
    case $opt in
        -*=*) arg=`echo "$opt" | sed 's/^[-_a-zA-Z0-9]*=//'` ;;
           *) arg='' ;;
    esac
    case $opt in
        -v|--version   ) opt_version=yes   ;;
        -h|--help      ) opt_help=yes      ;;
        --prefix=*     ) opt_prefix="$arg" ;;
        --tools=*      ) opt_tools="$arg"  ;;
        -* ) echo "openpkg:ERROR: Invalid command-line option \"$opt\"." 1>&2
             echo "openpkg:ERROR: Run \"$0 --help\" for list of valid options" 1>&2; exit 1 ;;
        *  ) break ;;
    esac
done

##
##  determine OpenPKG locations
##

#   determine path to OpenPKG instance
if [ ".$opt_prefix" != . ]; then
    OPENPKG_PREFIX="$opt_prefix"
fi
if [ ".$OPENPKG_PREFIX" = . ]; then
    OPENPKG_PREFIX="@l_prefix@"
fi
if [ ! -f "$OPENPKG_PREFIX/bin/openpkg" ]; then
    echo "openpkg:ERROR: no OpenPKG instance found under \"$OPENPKG_PREFIX\"" 1>&2
    exit 1
fi

#   allow convenient all-in-one specification of OpenPKG Tool Chain locations
if [ ".$opt_tool" != . ]; then
    OPENPKG_TOOLS="$opt_tools"
fi
if [ ".$OPENPKG_TOOLS" != . -a ".$OPENPKG_TOOLS_CMDPATH" = . ]; then
    OPENPKG_TOOLS_CMDPATH="$OPENPKG_TOOLS/cmd"
fi
if [ ".$OPENPKG_TOOLS" != . -a ".$OPENPKG_TOOLS_APIPATH" = . ]; then
    OPENPKG_TOOLS_APIPATH="$OPENPKG_TOOLS/api"
fi

#   determine path to OpenPKG Tool Chain commands
cmdpath="$OPENPKG_PREFIX/libexec/openpkg"
if [ -d "$OPENPKG_PREFIX/libexec/openpkg-tools" ]; then
    #   openpkg-tools package overrides
    cmdpath="$OPENPKG_PREFIX/libexec/openpkg-tools:$cmdpath"
fi
if [ ".$OPENPKG_TOOLS_CMDPATH" != . ]; then
    #   user supplied path overrides
    cmdpath=`echo "$OPENPKG_TOOLS_CMDPATH" | sed -e "s;@;$cmdpath;"`
fi
OPENPKG_TOOLS_CMDPATH=`echo "$cmdpath" | sed -e 's/::/:/g' -e 's/^://' -e 's/:$//'`

#   determine path to OpenPKG Tool Chain API
apipath=""
if [ -d "$OPENPKG_PREFIX/lib/openpkg-tools" ]; then
    #   openpkg-tools package overrides
    apipath="$OPENPKG_PREFIX/lib/openpkg-tools:$apipath"
fi
if [ ".$OPENPKG_TOOLS_APIPATH" != . ]; then
    #   user supplied path overrides
    apipath=`echo "$OPENPKG_TOOLS_APIPATH" | sed -e "s;@;$apipath;"`
fi
OPENPKG_TOOLS_APIPATH=`echo "$apipath" | sed -e 's/::/:/g' -e 's/^://' -e 's/:$//'`

#   export variables into environment
export OPENPKG_PREFIX
export OPENPKG_TOOLS
export OPENPKG_TOOLS_CMDPATH
export OPENPKG_TOOLS_APIPATH

##
##  determine command details and execute command appropriately
##

#   command line sanity check
if [ $# -eq 0 ]; then
    echo "openpkg:ERROR: Invalid command-line arguments." 1>&2
    echo "openpkg:ERROR: Run \"$0 --help\" for list of valid arguments." 1>&2
    exit 1
fi

#   implement stand-alone "--help" option
if [ ".$opt_help" = .yes ]; then
    release=`$OPENPKG_PREFIX/libexec/openpkg/rpm --eval '%{l_openpkg_release}'`
    echo ""
    echo "This is $release <http://www.openpkg.org/>"
    echo "Cross-Platform Unix Software Packaging Facility"
    echo ""
    echo "Copyright (c) 2000-2004 The OpenPKG Project <http://www.openpkg.org/>"
    echo "Copyright (c) 2000-2004 Ralf S. Engelschall <rse@engelschall.com>"
    echo "Copyright (c) 2000-2004 Cable & Wireless <http://www.cw.com/>"
    echo ""
    echo "The command \"@l_prefix@/bin/openpkg\" is the official command-line"
    echo "execution frontend of the OpenPKG tool chain. Its usage is:"
    echo ""
    echo "  \$ @l_prefix@/bin/openpkg [<option> ...] \\"
    echo "     <command> [<command-option> ...] [<command-argument> ...]"
    echo ""
    echo "where <option> is one of the following global options:"
    echo "  -p, --prefix    sets the OpenPKG instance prefix   (also: \$OPENPKG_PREFIX)"
    echo "  -t, --tools     sets the OpenPKG tool chain prefix (also: \$OPENPKG_TOOLS)"
    echo "  -v, --version   display OpenPKG version/release"
    echo "  -h, --help      display this usage help message"
    echo ""
    echo "where <command> is one of the following commands:"
    echo "  rpm             (provided by bootstrap package)"
    echo "  rpmbuild        (provided by bootstrap package)"
    echo "  rpm2cpio        (provided by bootstrap package)"
    echo "  rpm-config      (provided by bootstrap package)"
    echo "  uuid            (provided by bootstrap package)"
    echo "  rc              (provided by bootstrap package)"
    echo "  lsync           (provided by bootstrap package)"
    echo "  man             (provided by bootstrap package)"
    #   install command intentionally left out in above display!
    for cmd in rpm rpmbuild rpm2cpio rpm-config uuid rc lsync man install; do
        id=`echo "$cmd" | sed -e 's/-/_/g'`
        eval "__cmd_seen_$id=yes"
    done
    OIFS="$IFS"; IFS=":"
    for dir in $OPENPKG_TOOLS_CMDPATH; do
        IFS="$OIFS"
        for cmd in `cd $dir 2>&1 && echo *`; do
            cmd=`echo "$cmd" | sed -e 's/\.sh$//' -e 's/\.pl$//' -e 's;^;X;' -e 's;^X\([a-zA-Z][a-zA-Z0-9_-]*\)$;\1;' -e 's;^X.*$;;'`
            if [ ".$cmd" != . ]; then
                id=`echo "$cmd" | sed -e 's/-/_/g' -e 's/\.sh$//' -e 's/\.pl$//'`
                eval "seen=\$__cmd_seen_$id"
                if [ ".$seen" != .yes ]; then
                    echo "$cmd" | awk '{ printf("  %-15s (provided by addon package)\n", $0); }'
                fi
            fi
        done
    done
    IFS="$OIFS"
    echo ""
    echo "where <command-option> and <command-argument> are <command> specific"
    echo "options and arguments. Run \"@l_prefix@/bin/openpkg <command> --help\""
    echo "and \"@l_prefix@/bin/openpkg man <command>\" for more details."
    echo ""
    exit 0
fi

#   implement stand-alone "--version" option
if [ ".$opt_version" = .yes ]; then
    release=`$OPENPKG_PREFIX/libexec/openpkg/rpm --eval '%{l_openpkg_release}'`
    version=`$OPENPKG_PREFIX/libexec/openpkg/rpm -q --qf '%{version}' openpkg`
    echo "$release ($version)"
    exit 0
fi

#   iterate over all command directories
cmd="$1"
shift
cmd_path=""
cmd_shell=""
OIFS="$IFS"; IFS=":"
for dir in $OPENPKG_TOOLS_CMDPATH; do
    IFS="$OIFS"
    if [ -x "$dir/$cmd" ]; then
        #   found executable stand-alone binary
        cmd_path="$dir/$cmd"
        cmd_shell=""
        break
    elif [ -f "$dir/$cmd.sh" ]; then
        #   found non-executable Bourne-Shell script
        cmd_path="$dir/$cmd.sh"
        cmd_shell="$OPENPKG_PREFIX/lib/openpkg/bash"
        break
    elif [ -f "$dir/$cmd.pl" ]; then
        #   found non-executable Perl script
        cmd_path="$dir/$cmd.pl"
        if [ -x "$OPENPKG_PREFIX/bin/perl" ]; then
            cmd_shell="$OPENPKG_PREFIX/bin/perl"
        else
            cmd_shell=`$OPENPKG_PREFIX/lib/openpkg/shtool path -m perl 2>&1`
            if [ ".$cmd_shell" = . ]; then
                echo "openpkg:ERROR: No Perl interpreter found in \$PATH" 1>&2
                exit 1
            fi
        fi
        #   provide module include path(s) to API
        OIFS="$IFS"; IFS=":"
        for dir2 in $OPENPKG_TOOLS_APIPATH; do
            IFS="$OIFS"
            cmd_shell="$cmd_shell -I$dir2"
        done
        IFS="$OIFS"
        break
    fi
done
IFS="$OIFS"
if [ ".$cmd_path" = . ]; then
    echo "openpkg:ERROR: No such command \"$cmd\" found in command path" 1>&2
    echo "openpkg:ERROR: ($OPENPKG_TOOLS_CMDPATH)." 1>&2
    echo "openpkg:ERROR: Set \$OPENPKG_TOOLS_CMDPATH appropriately." 1>&2
    echo "openpkg:ERROR: Run \"$0 --help\" for list of valid commands." 1>&2
    exit 1
fi

#   execute command and save return code
eval "$cmd_shell $cmd_path \${1+\"\$@\"}"
rc=$?

#   execution result check and graceful termination
if [ $rc -ne 0 ]; then
    echo "openpkg:ERROR: Command \"$cmd\" failed (return code was $rc)" 1>&2
fi

#   exit and pass cmd return code to caller
exit $rc

