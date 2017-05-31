## Checks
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

## Operations
String concatenation:
```sh
part1="con"
part2="catenate"
x=$part1$part2
echo $x            # displays "concatenate"
```
