## Code snippets
Is a program installed?
```sh
if [ ! -x "$(command -v foo)" ]; then
	echo "program not installed"
fi
```

Does a directory exist?
```sh
if [ ! -d foo ]; then
    echo "directory not found"
fi
```

Does a file exist?
```sh
if [ ! -f foo ]; then
    echo "file not found"
fi
```

Is variable defined?
```sh
if [ -z foo ]; then
	echo "variable not defined"
fi
```

Are correct number arguments given?
```sh
numExpectedArgs=1
if [ $# -ne $numExpectedArgs ]; then
	echo "incorrect number args given"
fi
```

## Control flow
For loop
```sh
# loop over arguments
for i in $*; do
	echo $i
done
```

If Conditions
```sh
num=1
if [ $num -eq 1 ]; then
	echo Integers use \"-eq\" and syntactically-similar operators
else
	echo Will not print
fi
```

```sh
if [ ]; then
	echo Will not print
fi
```

```sh
if [ 0 ]; then
	echo 0 evaluates to true
fi
```

```sh
if [ 1 ]; then
	echo 1 also evaluates to true
fi
```

```sh
str="Hello"
if [ $str == "Hello" ]; then
	echo Strings are compared with \"==\"
else
	echo Will not print
fi
```

```sh
if [[ 0 && 0 ]]; then
	echo "Use double-brackets, [[ ]] when using logical operators lik &&"
fi
```

## Operators
String concatenation:
```sh
part1="con"
part2="catenate"
x=$part1$part2
echo $x            # concatenate
```

Math:
```sh
x=6
y=3
echo $(($x/$y))
```

## Writing to a file
```sh
newFile="foo"

# writes the lines b/n the two "EOF" delimiters
cat > $newFile << EOF
echo args: \$*       # some args
EOF

# executes script that was just written to file
./$newFile some args
```

## Miscellaneous
### Date and time
```sh
echo  $(date +"%T")       # e.g. 10:42:08
```

```sh
echo  $(date)       # e.g. Thu, Jun 1, 2017 10:42:16 AM
```