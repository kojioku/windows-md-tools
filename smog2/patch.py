"""Changes to SMOG 2 so that it runs on Windows (run in the top folder of the SMOG 2 source).

SMOG 2 calls a few Unix commands through the shell: `which java`, `mv`, `rm` and `date`. Windows
has none of them. Each is replaced by Perl's own equivalent (a search of PATH, rename, unlink,
localtime), which behaves the same on Linux, so the Linux build in the same workflow runs the
patched source too. The paths in the java command (SCM.jar, the template's .bif and the files it
reads and writes) are quoted: a path with a space would split. Nothing else changes.
"""
import pathlib


def edit(path, pairs):
    p = pathlib.Path(path)
    s = p.read_text(encoding="utf-8")
    for old, new, count in pairs:
        assert s.count(old) == count, (path, old, s.count(old))
        s = s.replace(old, new)
    p.write_text(s, encoding="utf-8")


edit("src/smog_common.pm", [
    ("\t$checkPackage=`which java `;\n",
     "\t$checkPackage=\"\";\n"
     "\tfor my $d (split(($^O eq \"MSWin32\" ? \";\" : \":\"), ($ENV{PATH} // \"\"))) {\n"
     "\t\tfor my $n (\"java\", \"java.exe\") { if (-f \"$d/$n\") { $checkPackage=\"$d/$n\"; last; } }\n"
     "\t\tlast if length($checkPackage);\n"
     "\t}\n", 1),
    ('\t\t\tsystem("mv $filen $buname");\n', "\t\t\trename($filen, $buname);\n", 1),
    ("\tmy $date=`date`;\n", "\tmy $date=scalar(localtime());\n", 1),
])
edit("src/PDB_Bonded.pm", [
    ("\t\t\t`mv $fileName $fileName.ShadowOutput`;\n", "\t\t\trename($fileName, \"$fileName.ShadowOutput\");\n", 1),
    ("\t\t\t`rm $fileName`;\n", "\t\t\tunlink($fileName);\n", 1),
])
edit("src/smogv2", [
    ("`rm $groFile4SCM`;", "unlink($groFile4SCM);", 2),
    ("`rm $topFile4SCM`;", "unlink($topFile4SCM);", 2),
    ('system("java $memoryMax -jar $ENV{SMOG_PATH}/src/tools/SCM.jar -g $groFile4SCM -freecoor -t $topFile '
     '-o $shadowFile -ch $ndxFile $SCMparams ");',
     'system("java $memoryMax -jar \\"$ENV{SMOG_PATH}/src/tools/SCM.jar\\" -g \\"$groFile4SCM\\" -freecoor '
     '-t \\"$topFile\\" -o \\"$shadowFile\\" -ch \\"$ndxFile\\" $SCMparams ");', 1),
    # the template's .bif lives under SMOG_PATH, which may hold a space ("Unrecognized argument: 2")
    ("-bif $bifForSCM ", '-bif \\"$bifForSCM\\" ', 2),
])
print("patched: which java, mv, rm, date -> Perl; paths in the java command quoted")
