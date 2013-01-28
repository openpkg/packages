#!@l_prefix@/bin/perl
##
##  fontface -- Font Conversion Utility for Web usage via CSS @font-face
##  Copyright (c) 2010 Ralf S. Engelschall <rse@engelschall.com>
##  Licensed under GPL <http://www.gnu.org/licenses/gpl.txt>
##  fontface.pl: Tool Implementation (language: Perl/5)
##

#   external requirements
use IO::All;
use Getopt::Long;
use POSIX;

#   parse command line arguments
my $opt = {
    -trace       => 0,
    -verbose     => 0,
    -outputdir   => ".",
    -unicode     => 'U+00-FF',
    -scale       => 0,
    -simplify    => 0,
    -round       => 0,
    -autohint    => 0,
    -autoinst    => 0,
    -nokerning   => 0,
    -nolocal     => 0,
    -fullfamily  => 0,
    -specimen    => '@l_prefix@/share/fontface/fontface.html',
    -fontforge   => '@l_prefix@/bin/fontforge',
    -fontfixname => '@l_prefix@/bin/font-fixname',
    -ttf2eot     => '@l_prefix@/bin/ttf2eot',
    -cufon       => '@l_prefix@/bin/cufon'
};
my $p = new Getopt::Long::Parser;
$p->configure("bundling");
$p->configure("require_order");
$p->getoptions(
    "t|trace"       => \$opt->{-trace},
    "v|verbose"     => \$opt->{-verbose},
    "o|outputdir=s" => \$opt->{-outputdir},
    "u|unicode=s"   => \$opt->{-unicode},
    "x|scale=i"     => \$opt->{-scale},
    "s|simplify=i"  => \$opt->{-simplify},
    "r|round"       => \$opt->{-round},
    "h|autohint"    => \$opt->{-autohint},
    "i|autoinst"    => \$opt->{-autoinst},
    "k|nokerning"   => \$opt->{-nokerning},
    "l|nolocal"     => \$opt->{-nolocal},
    "f|fullfamily"  => \$opt->{-fullfamily},
    "specimen=s"    => \$opt->{-specimen},
    "fontforge=s"   => \$opt->{-fontforge},
    "fontfixname=s" => \$opt->{-fontfixname},
    "ttf2eot=s"     => \$opt->{-ttf2eot},
    "cufon=s"       => \$opt->{-cufon}
)   or die "option parsing failed";
my $file = $ARGV[0]
    or die "no input font given";

#   helper function for running an external command
sub run {
    my ($cmd) = @_;
    if ($opt->{-trace}) {
        print "\$ $cmd\n";
    }
    my $rc = system($cmd);
    if ($rc != 0) {
        print STDERR "$0: ERROR: command failed with non-zero result code\n";
        exit(1);
    }
}

#   helper function for displaying verbose output
sub verbose {
    my ($msg) = @_;
    if ($opt->{-verbose}) {
        print "++ $msg\n";
    }
}

#   import original font (OTF, TTF or any other format)
#   and generate a symbol-reduced OTF file which then
#   acts as the base for all further conversions
verbose("importing and reducing source font into OTF format");
my ($unicode_from, $unicode_to) =
    ($opt->{-unicode} =~ m/^U\+([\da-fA-F]+)-([\da-fA-F]+)$/);
my $script =
    "Open(\$1,1);" .
    "if(\$iscid);CIDFlatten();endif;" .
    "Reencode(\"unicode\");" .
    "SelectNone();" .
	"SelectMoreSingletons(0u20);" .
	sprintf("SelectMore(0u%s,0u%s);", $unicode_from, $unicode_to) .
	"SelectInvert();" .
	"DetachAndRemoveGlyphs();" .
	"SelectAll();" .
    ($opt->{-scale} > 0 ? sprintf("ScaleToEm(%d);", $opt->{-scale}) : "") .
    ($opt->{-simplify} > 0 ? sprintf("Simplify(1|2|4|8|32|64,%d);", $opt->{-simplify}) : "") .
    ($opt->{-round} ? "RoundToInt();" : "") .
    ($opt->{-nokerning} ? "RemoveAllKerns();" : "") .
    ($opt->{-autohint} ? "AutoHint();" : "") .
    ($opt->{-autoinst} ? "AutoInst();" : "") .
    "Generate(\$2);" .
    "Close()";
my $otf = $file;
$otf =~ s/^([^\/]+)$/.\/$1/s;
$otf =~ s/^.*\//$opt->{-outputdir}\//s;
$otf =~ s/\.[^.]+$/.otf/s;
run("$opt->{-fontforge} -c '$script' $file $otf 2>/dev/null");

#   convert OTF to TTF
verbose("converting font from OTF into TTF format");
my $ttf = $otf; $ttf =~ s/\.otf$/.ttf/s;
run("$opt->{-fontforge} -c 'Open(\$1);Generate(\$2);Close()' $otf $ttf 2>/dev/null");
run("$opt->{-fontfixname} $ttf $ttf.new && mv $ttf.new $ttf");

#   convert TTF to EOT
#   (we use TTF instead of OTF as ttf2eot only accepts TTF)
verbose("converting font from TTF into EOT format");
my $eot = $ttf; $eot =~ s/\.ttf$/.eot/;
run("$opt->{-ttf2eot} <$ttf >$eot");

#   convert OTF to SVG
verbose("converting font from OTF into SVG format");
my $svg = $otf; $svg =~ s/\.otf$/.svg/;
run("$opt->{-fontforge} -c 'Open(\$1);Generate(\$2);Close()' $otf $svg 2>/dev/null");

#   convert TTF to WOFF
#   (we use TTF instead of OTF because OTF causes a WOFF which renders strange in IE)
verbose("converting font from TTF into WOFF format");
my $woff = $ttf; $woff =~ s/\.ttf$/.woff/;
run("$opt->{-fontforge} -c 'Open(\$1);Generate(\$2);Close()' $ttf $woff 2>/dev/null");

#   convert OTF to CUFON
verbose("converting font from OTF into CUFON format");
my $cufon = $otf; $cufon =~ s/\.otf$/.cufon/;
run("$opt->{-cufon} -m -u 'U+????' $otf >$cufon 2>/dev/null");

#   generate corresponding CSS snippet
my $font_family  = '';
my $font_weight  = 'normal';
my $font_style   = 'normal';
my $font_stretch = 'normal';
my $font_variant = 'normal';
my $font_svgid   = '';

#   determine font family/weight/style/stretch via SVG
my $xml < io($svg);
if ($xml =~ m/\s+font-family="(.+?)"/s)  { $font_family  = $1; }
if ($xml =~ m/\s+font-weight="(.+?)"/s)  { $font_weight  = $1; }
if ($xml =~ m/\s+font-style="(.+?)"/s)   { $font_style   = $1; }
if ($xml =~ m/\s+font-stretch="(.+?)"/s) { $font_stretch = $1; }
if ($xml =~ m/\s+font-variant="(.+?)"/s) { $font_variant = $1; }
if ($xml =~ m/<font\s+id="(.+?)"/s)      { $font_svgid   = $1; }

#   fix weight
if ($font_weight =~ m/^\d+$/) {
    #    While Firefox, Internet Explorer and Opera have no problem
    #    with "font-weight" which is not a multiple of 100, OmniWeb,
    #    Safari and Chrome dislike it and seem to treat the font then
    #    incorrectly. So, always round down to the next multiple of 100.
    if ((0+$font_weight) % 100 != 0) {
        $font_weight = "" . POSIX::floor($font_weight);
    }

    #   translate weight to names which have a fixed mapping
    if    ($font_weight == 400) { $font_weight = "normal"; }
    elsif ($font_weight == 700) { $font_weight = "bold";   }
}

#   determine font name and version via explicit query
my $fontforge = {};
my @vars = qw(fullname fontname);
my $cmd = "$opt->{-fontforge} -c 'Open(\$1);";
foreach my $var (@vars) {
    $cmd .= ";Print(\$$var)";
}
$cmd .= ";Close()' $otf 2>/dev/null";
my $output = `$cmd`;
my @output = split(/\r?\n/, $output);
my $i = 0; foreach my $var (@vars) { $fontforge->{$var} = $output[$i++] };
my $font_fullname  = $fontforge->{"fullname"};
my $font_fontname  = $fontforge->{"fontname"};

#   optionally make the "font-family" include all other "font-*"
#   information (this is necessary to workaround Opera and IE bugs which
#   require unique "font-family" when loading multiple fonts of the same
#   family) we have to keep the name extension very short as Internet
#   Explorer ignores all fonts with a name longer than 32 characters.
if ($opt->{-fullfamily}) {
    my $id = "";
    $id .= uc(substr($font_style,   0, 1));
    $id .= uc(substr($font_weight,  0, 1));
    $id .= uc(substr($font_stretch, 0, 1));
    $id .= uc(substr($font_variant, 0, 1));
    $font_family .= " " . $id;
}

#   generate CSS text snippet
my $css = $otf; $css =~ s/\.otf$/.css/;
my $specimen = $otf; $specimen =~ s/\.otf$/.html/;
$woff =~ s/^.*\///;
$otf  =~ s/^.*\///;
$eot  =~ s/^.*\///;
$ttf  =~ s/^.*\///;
$svg  =~ s/^.*\///;
my $txt = "";
$txt .= "\n" .
        "/* $font_fullname */\n" .
        "\@font-face {\n" .
        "    font-family:  '$font_family';\n" .
        "    src:          url('$eot');\n" .
        "    src:          ";
if (not $opt->{-nolocal}) {
    $txt .=                   "local('$font_fullname'),\n";
    $txt .= "                  local('$font_fontname'),\n" if ($font_fullname ne $font_fontname);
}
else {
    $txt .=                   "local('*'),\n";
}
$txt .= "                  url('$eot?#iefix') format('embedded-opentype'),\n" .
        "                  url('$otf') format('opentype'),\n" .
        "                  url('$ttf') format('truetype'),\n" .
        "                  url('$woff') format('woff'),\n" .
        "                  url('$svg#$font_svgid') format('svg');\n" .
        "    font-style:   $font_style;\n" .
        "    font-weight:  $font_weight;\n" .
        "    font-stretch: $font_stretch;\n" .
        "    font-variant: $font_variant;\n" .
        "}\n" .
        "\n";

#   write out CSS text snippet
verbose("generating CSS text snippet");
$txt > io($css);
print $txt if ($opt->{-verbose});

#   generate HTML specimen page
verbose("generating HTML specimen page");
my $html < io($opt->{-specimen});
my $xxx = $css;
$xxx =~ s/^.*\/([^\/]+)$/$1/s;
$html =~ s/\@font-cssfile\@/$xxx/sg;
$html =~ s/\@font-fullname\@/$font_fullname/sg;
$html =~ s/\@font-fontname\@/$font_fontname/sg;
$html =~ s/\@font-family\@/$font_family/sg;
$html =~ s/\@font-style\@/$font_style/sg;
$html =~ s/\@font-weight\@/$font_weight/sg;
$html =~ s/\@font-stretch\@/$font_stretch/sg;
$html =~ s/\@font-variant\@/$font_variant/sg;
$html > io($specimen);

