```
awk
	In a file with columns separated by whitespace, print value of jth column
	for the row where the ith column has value x
		awk '$i == "x" {print $j}' <file>
dirs
	-print stack of directories added by pushd
find <starting dir> -name <expression>
	Find files matching the expression
	e.g. find -regex ".*\.r" > log
		Outputs a list of file locations for file locations in current dir. and
		all sub. dirs. The search string is the file path, so to match any file
		in current dir., need to search for "./<search>", searching whole sub-tree
		for a file it is easiest just to do ".*<search>"
pushd <path/to/directory>
	-add path to stack
popd
	-change current directory to the one on top of stack
sed -i<saved backup of orig. file w/ this added to extension> 's/<string to match>/<replacement string>/g' <input file>
	-Regex search and replace
	Replace all tabs with commas
		sed -i 's/\t/,/g' <input file>
	Display ith line of file (-n suppresses printing of all the other lines)
		sed -n '<i>p' <file>
	Display range of lines in file between i and j (both inclusive)
		(-n suppresses printing of all the other lines)
		sed -n '<i>,<j>p' <file>
	Display all but last line
		sed \$d <file>

	http://sharadchhetri.com/2014/08/08/print-particular-line-number-using-sed-command/
sort <input>
	Sorts input
uniq <option> <input>
	-Look at adjacent lines
	-Options:
		-d: display one duplicate line per group
		-D: display all duplicate lines
vim <new or existing file>
	-b: binary mode, displays line endings

Functions:
function <name>
	Accessing function parameters:
		[a] All function parameters or arguments can be accessed via $1, $2, $3,..., $N.
		[b] $* or $@ holds all parameters or arguments passed to the function.
		[c] $# holds the number of positional parameters passed to the function.
		[d] An array variable called FUNCNAME contains the names of all shell functions currently in the execution call stack.
		(from https://www.cyberciti.biz/faq/unix-linux-bash-function-number-of-arguments-passed/)
		$0 holds name of current script


IO Operators
	|
		pipe output from previous command to input of next command
	>filename
		send output from previous command to file (overwrite file) instead of terminal
	>>filename
		same as >, but appends to file
	&>filename
		send stderr and stdout to filename (overwrite file)
		This is semantically equivalent to: >filename 2>&1, which redirects
		stdout to filename, and then sets stderr to the same file descriptor as stdout
	&>>filename
		same as &>, but appends to file
		This is semantically equivalent to: >>filename 2>&1, which redirects
		stdout to filename, and then sets stderr to the same file descriptor as stdout


	Notes:
		attempting redirection to a filename that is a number will cause
		the number to be interpreted as a file descriptor

PATH variable
	cgottsacker@PARKSLAB /cygdrive/e/condor_tools
	$ log_summary.sh
	bash: log_summary.sh: command not found

	cgottsacker@PARKSLAB /cygdrive/e/condor_tools
	$ export PATH=$PATH:.

	cgottsacker@PARKSLAB /cygdrive/e/condor_tools
	$ log_summary.sh
	Usage: ./log_summary.sh path/to/chtc/log_file
```