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
if [ ! -f $1 ]; then
    echo "file not found"
fi
```
