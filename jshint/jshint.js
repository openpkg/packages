
/*  compatibility between NodeJS and Rhino  */
if (typeof print === 'undefined')
    print = console.log;
if (typeof console === 'undefined')
    console = { log: print };
if (typeof process !== 'undefined')
    arguments = process.argv.splice(2); 
if (typeof quit === 'undefined')
    quit = process.exit;
if (typeof readFile === 'undefined') {
    var fs = require("fs");
    readFile = function (filename) { return fs.readFileSync(filename, "utf-8"); };
}

(function (a) {
    var options = {
        asi          : false, // if automatic semicolon insertion should be tolerated
        bitwise      : false, // if bitwise operators should not be allowed
        boss         : false, // if advanced usage of assignments should be allowed
        browser      : false, // if the standard browser globals should be predefined
        camelcase    : false, // if identifiers should be required in camel case
        couch        : false, // if CouchDB globals should be predefined
        curly        : false, // if curly braces around all blocks should be required
        debug        : false, // if debugger statements should be allowed
        devel        : false, // if logging globals should be predefined (console, alert, etc.)
        dojo         : false, // if Dojo Toolkit globals should be predefined
        eqeqeq       : false, // if === should be required
        eqnull       : false, // if == null comparisons should be tolerated
        es5          : false, // if ES5 syntax should be allowed
        esnext       : false, // if es.next specific syntax should be allowed
        evil         : false, // if eval should be allowed
        expr         : false, // if ExpressionStatement should be allowed as Programs
        forin        : false, // if for in statements must filter
        funcscope    : false, // if only function scope should be used for scope tests
        globalstrict : false, // if global "use strict"; should be allowed (also enables 'strict')
        immed        : false, // if immediate invocations must be wrapped in parens
        iterator     : false, // if the `__iterator__` property should be allowed
        jquery       : false, // if jQuery globals should be predefined
        lastsemic    : false, // if semicolons may be ommitted for the trailing statements inside of a one-line blocks.
        latedef      : false, // if the use before definition should not be tolerated
        laxbreak     : false, // if line breaks should not be checked
        laxcomma     : false, // if line breaks should not be checked around commas
        loopfunc     : false, // if functions should be allowed to be defined within loops
        mootools     : false, // if MooTools globals should be predefined
        multistr     : false, // allow multiline strings
        newcap       : false, // if constructor names must be capitalized
        noarg        : false, // if arguments.caller and arguments.callee should be disallowed
        node         : false, // if the Node.js environment globals should be predefined
        noempty      : false, // if empty blocks should be disallowed
        nonew        : false, // if using `new` for side-effects should be disallowed
        nonstandard  : false, // if non-standard (but widely adopted) globals should be predefined
        nomen        : false, // if names should be checked
        onevar       : false, // if only one var statement per function should be allowed
        onecase      : false, // if one case switch statements should be allowed
        passfail     : false, // if the scan should stop on first error
        plusplus     : false, // if increment/decrement should not be allowed
        proto        : false, // if the `__proto__` property should be allowed
        prototypejs  : false, // if Prototype and Scriptaculous globals should be predefined
        regexdash    : false, // if unescaped first/last dash (-) inside brackets should be tolerated
        regexp       : false, // if the . should not be allowed in regexp literals
        rhino        : false, // if the Rhino environment globals should be predefined
        undef        : false, // if variables should be declared before used
        unused       : false, // if variables should be always used
        scripturl    : false, // if script-targeted URLs should be tolerated
        shadow       : false, // if variable shadowing should be tolerated
        smarttabs    : false, // if smarttabs should be tolerated (http://www.emacswiki.org/emacs/SmartTabs)
        strict       : false, // require the "use strict"; pragma
        sub          : false, // if all forms of subscript notation are tolerated
        supernew     : false, // if `new function () { ... };` and `new Object;` should be tolerated
        trailing     : false, // if trailing whitespace rules apply
        validthis    : false, // if 'this' inside a non-constructor function is valid.  This is a function scoped option only.
        withstmt     : false, // if with statements should be allowed
        white        : false, // if strict whitespace rules apply
        worker       : false, // if Web Worker script symbols should be allowed
        wsh          : false, // if the Windows Scripting Host environment globals should be predefined
        yui          : false, // YUI variables should be predefined
        maxlen       : 120,
        indent       : 4,
        maxerr       : 100,
        predef       : false,
        quotmark     : "double", //'single'|'double'|true
        scope        : "",
        maxstatements: 20,    // {int} max statements per function
        maxdepth     : 9,     // {int} max nested block depth per function
        maxparams    : 9,     // {int} max params per function
        maxcomplexity: 0      // {int} max cyclomatic complexity per function
    };

    var k;
    var m
    for (k = 0; k < a.length; k++) {
        if (   a[k].substring(0, 1) != '-'
            && a[k].substring(0, 1) != '+')
            break;
        var name = a[k]
        var value = name.substring(0, 1) == "+" ? true : false;
        name = name.substring(1)
        if ((m = name.match(/^(.+)=(.+)$/))) {
            name  = m[1]
            value = m[2]
        }
        if (options[name] == undefined) {
            print("jshint: ERROR: invalid command line option \"" + a[k] + "\"");
            quit(1);
        }
        options[name] = value
    }

    var e, i, input;
    if (!a[k]) {
        var o = "";
        for (opt in options) {
            if (typeof options[opt] == "boolean")
                o += " [+|-" + opt + "]"
            else
                o += " [+" + opt + "=<value>]"
        }
        print("jshint: USAGE: jshint" + o + " <javascript-file>");
        quit(1);
    }
    input = readFile(a[k]);
    if (!input) {
        print("jshint: ERROR: couldn't open file '" + a[k] + "'.");
        quit(1);
    }
    if (!JSHINT(input, options)) {
        for (i = 0; i < JSHINT.errors.length; i += 1) {
            e = JSHINT.errors[i];
            if (e) {
                print('jshint: ERROR: line ' + e.line + ' character ' +
                        e.character + ': ' + e.reason);
                print(e.evidence || '');
                var prefix = "";
                for (var j = 0; j < e.character - 1; j++)
                    prefix += " ";
                print(prefix + '^');
            }
        }
        quit(2);
    } else
        quit();
}(arguments));

