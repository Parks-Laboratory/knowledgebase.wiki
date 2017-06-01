## Writing to a file
```sh
newFile="foo"

# writes the lines b/n the two "EOF" delimiters
cat > $newFile << EOF
echo args: \$*       # args: some args 
                     # (Note: $* must be escaped so that it is not evaluated before being written to file)
EOF

# executes script that was just written to file
./$newFile some args
```

## Date and time
```sh
echo  $(date +"%T")       # e.g. 10:42:08
```

```sh
echo  $(date)       # e.g. Thu, Jun 1, 2017 10:42:16 AM
```