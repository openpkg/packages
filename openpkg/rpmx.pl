##
##  rpmx -- RPM eXtension (Perl program)
##  Copyright (c) 2000-2003 The OpenPKG Project <http://www.openpkg.org/>
##  Copyright (c) 2000-2003 Ralf S. Engelschall <rse@engelschall.com>
##  Copyright (c) 2000-2003 Cable & Wireless <http://www.cw.com/>
##
##  list all files in the hierarchy which are not listed in RPM database
##  $ rpm --stowaway
##
##  update the package sources by downloading missing files
##  $ rpm --fetch <spec-file>
##
##  make a proxy package
##  $ rpm --makeproxy <binary-rpm>
##

require 5.000;

use IO::File;
use IO::Handle;
use Data::Dumper;

$|++;

##  ______________________________________________________________________
##
##  Determine Configuration and Run-Time Information
##  ______________________________________________________________________
##

my $CFG = {
    'PRG' => {},
    'RC' => {},
    'OPT' => [],
    'OPT_OPT' => {},
    'OPT_ARG' => {},
    'ARG' => [],
};

#   determine path to executables
my $prefix = shift(@ARGV);
$CFG->{PRG}->{"rpm"}   = $prefix."/bin/rpm";
$CFG->{PRG}->{"curl"}  = $prefix."/lib/openpkg/curl";
$CFG->{PRG}->{"bzip2"} = $prefix."/lib/openpkg/bzip2";
$CFG->{PRG}->{"gzip"}  = $prefix."/lib/openpkg/gzip";

#   determine a few RPM rc-file configuration variables
my $var;
my $vars = '';
foreach $var (qw(
    _dbpath _rpmdir _srcrpmdir _tmppath
    _target
    l_prefix
    l_fetch_mirror_0 l_fetch_mirror_1 l_fetch_mirror_2 l_fetch_mirror_3 l_fetch_mirror_4 
    l_fetch_mirror_5 l_fetch_mirror_6 l_fetch_mirror_7 l_fetch_mirror_8 l_fetch_mirror_9 
    l_fetch_backup_0 l_fetch_backup_1 l_fetch_backup_2 l_fetch_backup_3 l_fetch_backup_4 
    l_fetch_backup_5 l_fetch_backup_6 l_fetch_backup_7 l_fetch_backup_8 l_fetch_backup_9 
    _httpproxy _httpport
    _ftpproxy _ftpport
)) {
    $vars .= "${var}=\%{${var}};";
}
my @assign = split(/;/, `$CFG->{PRG}->{"rpm"} --eval '$vars'`);
foreach $assign (@assign) {
    if ($assign =~ m|^(\S+)=(.*)$|s) {
	if ($2 ne '%{'.$1.'}') {
        	$CFG->{RC}->{$1} = $2;
	}
    }
}

#   parse argument line
#foreach my $arg (@ARGV) {
#    print "<$arg>";
#}
#print "\n";
my $op = 'pass';
my $isopt = 1;
my $isdef = 0;
my $optname = '';
my $arg;
foreach $arg (@ARGV) {
    if ($isdef) {
	if ($arg =~ /^(\S+)\s*(.+)/) {
		$CFG->{RC}->{$1} = $2;
	} else {
        	print STDERR "rpm: invalid macro definition '$arg'\n";
	}
	$isdef = 0;
	next;
    }
    if ($arg =~ m/^--(stowaway|fetch|makeproxy)$/) {
        $op = $1;
        next;
    }
    if ($arg eq '--define') {
	$isdef = 1;
	next;
    }
    if ($arg eq '--') {
        $isopt = 0;
        next;
    }
    if ($isopt) {
        push(@{$CFG->{OPT}}, $arg);
        if ($arg =~ m|^-.|) {
            $optname = $arg;
            $CFG->{OPT_OPT}->{$optname} = 1;
            $CFG->{OPT_ARG}->{$optname} = '--';
        }
        else {
            $CFG->{OPT_ARG}->{$optname} = $arg;
        } 
    }
    else {
        push(@{$CFG->{ARG}}, $arg);
    }
}
#print Data::Dumper->Dump([$CFG]);
if ($op eq 'pass') {
    # exec $CFG->{PRG}->{"rpm"} (@{$CFG->{OPT}}, @{$CFG->{ARG}});
}
else {
    my $rc;
    #eval "\$rc = \&op_${op}(\$CFG);";
    if ($op eq 'stowaway') {
        $rc = &op_stowaway($CFG);
    }
    elsif ($op eq 'fetch') {
        $rc = &op_fetch($CFG);
    }
    elsif ($op eq 'makeproxy') {
        $rc = &op_makeproxy($CFG);
    }
    exit($rc);
}

##  ______________________________________________________________________
##
##  Fetch an URL
##  ______________________________________________________________________
##

sub fetch_url {
    my ($CFG, $src, $dst) = @_;

    #   make sure file URLs have a fully-qualified scheme.
    if ($src =~ m|^/.+|) {
        $src = "file://$src" 
    }

    #   make sure only schemes curl(1) supports are used.
    if ($src !~ m;^(file|http|ftp)://.+;) {
        return "invalid URL - only file, http and ftp schemes supported";
    }

    {
	my($hpxy) = $CFG->{RC}->{"_httpproxy"};
	my($hprt) = $CFG->{RC}->{"_httpport"};
	my($fpxy) = $CFG->{RC}->{"_ftpproxy"};
	my($fprt) = $CFG->{RC}->{"_ftpport"};

	$hprt = 80 unless $hprt > 0;
	$fprt = 21 unless $fprt > 0;

	if (defined $hpxy && defined $hprt) {
		$hpxy .= ":$hprt";
	}
	if (defined $fpxy && defined $fprt) {
		$fpxy .= ":$fprt";
	}

	local($ENV{'http_proxy'}) = $hpxy;
	local($ENV{'ftp_proxy'}) = $fpxy;

	#   try to fetch the URL
	unlink("$dst.hdr");
	$rc = system($CFG->{PRG}->{"curl"} .
	             " --location" .
	             " --max-time 1800" .
	             " --connect-timeout 20" .
	             " --dump-header $dst.hdr" .
	             " --output '$dst' '$src'");

    }

    #   check whether command failed
    if ($rc != 0) {
        return "cURL error";
    }

    #   check whether remote sites failed
    if (-s "$dst.hdr") {
        open(FP, "<$dst.hdr");
        my $response = <FP>;
        close(FP);
        if ($response =~ m|^HTTP/[\d.]+\s+(\d+)|) {
            if ($1 ne 200) {
                $response =~ s|\n$||;
                unlink($dst);
                return $response;
            }
        }
    }
     
    #   cleanup
    unlink("$dst.hdr");

    return '';
}

##  ______________________________________________________________________
##
##  List all files which are not known to RPM
##  ______________________________________________________________________
##

sub op_stowaway {
    my ($CFG) = @_;
    my $file;

    my $prefix = $CFG->{RC}->{"l_prefix"};
    my $rpm = $CFG->{PRG}->{"rpm"};
    print "OpenPKG Hierarchy $prefix\n";
    my @known = `$rpm -qla`;
    my %known = ();
    foreach $file (@known) {
        $file =~ s|\n$||s;
        $known{$file} = 1;
    }
    my @exist = `cd $prefix && find . -print 2>/dev/null`;
    foreach $file (sort(@exist)) {
        $file =~ s|^\./|$prefix/|s;
        $file =~ s|\n$||s;
        next if ($file eq '.');
        if (not $known{$file}) {
            next if ($file =~ m|^$prefix/RPM/?|);
            print "$file\n";
        }
    }
    return 0; 
}

##  ______________________________________________________________________
##
##  Fetch Operation
##  ______________________________________________________________________
##

sub op_fetch {
    my ($CFG) = @_;
    
    if ($#{$CFG->{ARG}} ne 0) {
        print STDERR "rpm: option --fetch requires an argument\n";
        return 1;
    }
    my $spec = $CFG->{ARG}->[0];
    if (not -f $spec) {
        print STDERR "rpm: spec file `$spec' not found\n";
        return 1;
    }

    #   determine package name and source directory
    my $name = $spec;
    $name =~ s|\.[^.]+$||;
    $name =~ s|^.+/([^/]+)$|$1|;
    my $local_srcdir = `$CFG->{PRG}->{"rpm"} --define 'name $name' --eval '%_sourcedir'`;
    $local_srcdir =~ s|\n+$||s;
    my $local_specdir = `$CFG->{PRG}->{"rpm"} --define 'name $name' --eval '%_specdir'`;
    $local_specdir =~ s|\n+$||s;

    #   make sure source and spec directory actually exists
    if (not -d $local_srcdir) {
        print(STDERR "rpm: Creating directory $local_srcdir\n");
        system("mkdir $local_srcdir");
    }
    if (not -d $local_specdir) {
        print(STDERR "rpm: Creating directory $local_specdir\n");
        system("mkdir $local_specdir");
    }

    #   parse spec file
    my $DEF = {};
    my $SRC = {};
    open(SPEC, "<$spec");
    while (<SPEC>) {
        s|\n+$||s;
        if (m/^([a-zA-Z_][a-zA-Z0-9_]*):\s*(.+?)\s*$/) {
            $DEF->{lc($1)} = $2;
        }
        if (m/^%define\s+([a-zA-Z_][a-zA-Z0-9_]*)\s+(.+?)\s*$/) {
            $DEF->{lc($1)} = $2;
        }
        if (m/^((Source|Patch)[0-9]+?):\s*(.+?)\s*$/i) {
            my ($remote_srcid, $remote_srcurl) = ($1, $3);

            #   determine expanded remote source location
            1 while ($remote_srcurl =~ s|%{?([a-zA-Z_][a-zA-Z0-9_]*)}?|$DEF->{lc($1)}|sge);
            my $remote_srcdir  = '';
            my $remote_srcfile = $remote_srcurl;
            if ($remote_srcfile =~ m|^(.+)/([^/]+)$|) {
                $remote_srcdir  = $1;
                $remote_srcfile = $2;
            }

            #   display remote source location
            my $file = $remote_srcfile;
            $file = substr($file, 0, 40) if (length($file) > 40);
            printf(STDERR "%-9s %-40s ", "$remote_srcid:", $file);

            if (-f "$local_srcdir/$remote_srcfile" or -f "$local_specdir/$remote_srcfile") {
                #   source already on local filesystem
                my $size;
                if (-f "$local_srcdir/$remote_srcfile") {
                    $size = (stat("$local_srcdir/$remote_srcfile"))[7];
                }
                else {
                    $size = (stat("$local_specdir/$remote_srcfile"))[7];
                }
                if ($size > 1024*1024) {
                    $size = sprintf("%.1fMB", $size / (1024*1024));
                }
                elsif ($size > 1024) {
                    $size = sprintf("%.0fKB", $size / 1024);
                }
                else {
                    $size = sprintf("%d", $size);
                }
                print STDERR "...OK [$size]\n";
            }
            else {
                #   fetch source onto local filesystem
                print STDERR "...MISSING\n";

                #   determine prioritized list of possible source locations
                my @fetch_srcdir = ();
                for ($i = 0; $i <= 9; $i++) {
                    my $url = $CFG->{RC}->{"l_fetch_mirror_$i"};
                    next if (not defined($url) or $url eq '' or $url eq '-');
                    1 while ($url =~ s|%{?([a-zA-Z_][a-zA-Z0-9_]*)}?|$DEF->{lc($1)}|sge);
                    push(@fetch_srcdir, $url);
                }
                push(@fetch_srcdir, $remote_srcdir);
                for ($i = 0; $i <= 9; $i++) {
                    my $url = $CFG->{RC}->{"l_fetch_backup_$i"};
                    next if (not defined($url) or $url eq '' or $url eq '-');
                    1 while ($url =~ s|%{?([a-zA-Z_][a-zA-Z0-9_]*)}?|$DEF->{lc($1)}|sge);
                    push(@fetch_srcdir, $url);
                }

                #   try to fetch from all possible locations
                foreach $fetch_srcdir (@fetch_srcdir) {
                    $fetch_srcdir =~ s|/+$||s;
                    print STDERR "rpm: Fetching from $fetch_srcdir/\n";
                    if (($err = &fetch_url($CFG, "$fetch_srcdir/$remote_srcfile", "$local_srcdir/$remote_srcfile"))) {
                        $err = substr($err, 0, 37)."..." if (length($err) > 40);
                        print STDOUT "rpm: Error: $err\n";
                        next;
                    }
                    last;
                }
                if (not -f "$local_srcdir/$remote_srcfile") {
                    print STDERR "rpm: Failed to fetch source file `$remote_srcfile'\n";
                    return 1;
                }
            }
        }
    }
    close(SPEC);

    return 0;
}

##  ______________________________________________________________________
##
##  Make Proxy Operation
##  ______________________________________________________________________
##

sub op_makeproxy {
    my ($CFG) = @_;

    if ($#{$CFG->{ARG}} != 0) {
        print STDERR "rpm: option --makeproxy requires exactly one argument\n";
        return 1;
    }
    my $perl    = $^X;
    my $prefix  = $CFG->{RC}->{"l_prefix"};
    my $rpm     = $CFG->{PRG}->{"rpm"};
    my $tmpdir  = $CFG->{RC}->{"_tmppath"};
    my @args = @{$CFG->{ARG}};
    if ($CFG->{OPT_ARG}->{"--prefix"} ne '') {
        unshift(@args, "--prefix=".$CFG->{OPT_ARG}->{"--prefix"});
    }
    exec $perl, "$prefix/lib/openpkg/mkproxyrpm.pl", "--rpm=$rpm", "--tmpdir=$tmpdir", @args;
}

