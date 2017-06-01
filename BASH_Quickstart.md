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
x=7
y=3
echo $(($x/$y))    # 2
```

## Builtin variables
Builtin | Description
------------ | -------------
$0 | path to current script
$1,$2,... | access 1st, 2nd, ... arguments
$* | holds all arguments
$# | holds the number of arguments
$? | exit code of last program to run
