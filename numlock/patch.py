import pathlib

p = pathlib.Path("src/main.cpp")
s = p.read_text(encoding="utf-8")

def sub(old, new):
    global s
    if s.count(old) != 1:
        raise SystemExit("anchor not found exactly once: " + old)
    s = s.replace(old, new)

sub('#include "qalculateqtsettings.h"\n', '#include "qalculateqtsettings.h"\n#include "numlock.h"\n')
sub("parser->process(app);", 'parser->addOption(QCommandLineOption("tray"));\n\tparser->process(app);')
sub("std::string homedir = getLocalDir();", "if(settings->allow_multiple_instances < 0) settings->allow_multiple_instances = 0;\n\tstd::string homedir = getLocalDir();")
sub("win->show();\n", 'numlock::install(win);\n\tif(!parser->isSet("tray")) win->show();\n')
p.write_text(s, encoding="utf-8")
