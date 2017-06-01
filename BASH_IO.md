## I/O Operators
Operator| Description
------------ | -------------
\| | pipe output from previous command to input of next command
\>*filename* | send output from previous command to file (overwrite file) instead of terminal
\>>*filename* | same as >, but appends to file
&>*filename* | send stderr and stdout to filename (overwrite file). This is semantically equivalent to: >filename 2>&1, which redirects stdout to filename, and then sets stderr to the same file descriptor as stdout
&>>*filename* | same as &>, but appends to file. This is semantically equivalent to: >>filename 2>&1, which redirects stdout to filename, and then sets stderr to the same file descriptor as stdout


Notes:
* attempting redirection to a filename that is a number will cause the number to be interpreted as a file descriptor
