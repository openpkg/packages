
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
    var options = {};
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
        options[name] = value
    }

    var e, i, input;
    if (!a[k]) {
        print("jshint: USAGE: jshint [-<option> ...] [+<option>[=<value>] ...] <javascript-file>");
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

