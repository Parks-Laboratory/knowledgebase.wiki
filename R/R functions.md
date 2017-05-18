```
base:
	c(<comma-separated-list>)
		Coercses items into a list
	cat(<data>,file = "<file>" [,append = TRUE])
		e.g.- cat("\n", file = "geno_females.csv", append = TRUE)
	colnames(<table>)
		Display columns for <table>
	data(<object_name>)
		Get data...from somewhere...
	Data import/export:
		read.csv("<csv_file>")
		read.table("<white_space_file>")
		write.csv(<table>,"<output_file.csv>", row.names = FALSE, quote = FALSE)
	<function_name>
		Displays CODE of function!
	<function_name>(<arg1>,<arg2>,...,<argn>)
		Calls function
	Install.packages("<package_name>")
		Install package from CRAN
	installed.packages()
		Returns list of installed packages
	lapply(<list>,<function_to_apply_to_each_element_of_list>,<optional_args_to_function>)
		Returns a list. Useful inside c() using paste() as function when paste() itself returns funky results...why?
	length(<object>) = <new_length>
		Shortens to <new_length> by discarding values, or lengthens by appending NA's
		e.g., length(empty_row) = ncol(pheno_data_by_sex) - 1
	.libPaths()
		View location of R libraries
	library(qtl)
		Load library (each time R is opened)
	list(<objects>)
		Make a new list with objects
	ls()
		View all objects in workspace
		-e.g. ls(pos="package:<package_name>"), displays all functions for <package_name>
	paste(<list>,collapse=<separator to insert between list-items>)
		Use to concatenate character-strings (use with c())
	proc.time()
		Use to time duration of code
		e.g.,
			ptm = proc.time()
			<some code here>
			proc.time() - ptm	// displays duration when code execution finishes
	rm(<file>)
		Removes file from workspace
		e.g. rm(list = ls() ): removes all variables in workspace
	save.image()
		Save work in case of unexpected failure
	setwd("<path/to/working_directory")
		Set working directory
	save.image("<path/to/saved_workspace.rdata>")
		Saves workspace, which will be loaded the next time R is started
		e.g. save.image("E:/cgottsacker/rqtl/default_workspace.RData")
	sink(<path/to/output>, )
	subset(<obj>, <select_expression>)
	typeof(<obj>)
		Find out type of object
	trimws(character-string, which=c("left","right","both") )
	unique(<obj>)
		Filter object to only distinct elements
	View(<obj>)
		Make table display all pretty-like

dplyr:
	filter(<data>,<condition>)
	group_by(<table>,<group_col>): group rows in <table>
		if they have the same value for <group_col>
	names(which.max(table(<col_name>))): returns the most common string in that group/column
	sample_n(<table>,<num_rows_to_select>): select random subset of rows
	sample_frac(<table>,<fraction_of_rows_to_select>): select random subset of rows
	summarise(<data>,<output_col_name>=<function_name>(<col_name_from_data>) )
		e.g. write.csv(summarise(group_by(males, Strain),Sex = names(which.max(table(Sex))), "Insulin pg/ml"=mean(Insulin.pg.ml),"HOMA-IR"=mean(HOMA.IR)), "pheno_males.csv", row.names = FALSE, quote = FALSE)

data.table:
	rbindlist(<list_of_lists> [,use.names=TRUE])
		Create new list with rows from all lists combined
		When use.names=TRUE, "binds items by matching column names"

qtl:
	read.cross()
		-Significant figures:
			-For each trait, all values have same decimal precision, which is the same
			precision as the value in that trait w/ the greatest decimal precision.
			Therefore, many individuals will have false precision
	<read.cross object> = drop.nullmarkers(<read.cross object>)
		exclude markers with no genotype data for any of the individuals
	<read.cross object> = est.rf(<read.cross object>)
		estimate recombination fractions between all pairs of markers
		(calculates LOD scores for the test of H0: r = 1/2)
	plot.scanone(<scanone object>)
		Plot up to 3 scanone objects at once
	scanone(<read.cross object>)
		Scan for QTL, scoring each marker for prob. that it is the sole QTL responsible
		for the phenotype.
	subset.scanone(<scanone object>)

Built-in fields:
	NA: missing value
	NULL: null object

Data types:
	data frames
		reorder columns:
			orig. order: <df>[,c(2,1,3,4)]
			new order:   <df>[,c(1,2,3,4)]
			Note: the first comma (",c(") keeps all rows as they are), use column indexes
		delete columns:
			<df> = <df>[-c(<comma-separated-list of columns, by index, to delete>)]

Lessons learned:
	-especially with high-level languages like R and Python, research the implementation/complexity
	of functions.

Operators:
	<element> %in% <data>
		Returns true if <element> is found in <data>, false otherwise
		where <data> can be a column, vector,...
	??<function_name>
		Search help pages for function_name:
	?<function_name>
		Open function_name's help page

RStudio:
	Run-button for Source Code:
		-pressing "run" runs the code line by line, based on the location of the cursor
	Ctrl + Enter:
		-Execute a line in source-file

R (interactive R session from command line):
	R
		-Starts interactive R session
	R CMD BATCH
		Unix/Windows:
			R CMD BATCH <options> "--args argname1='<argvalue 1>' argname2='<argvalue 2>'"

Rscript.exe:
	Rscript <file>.r <arguments to <file>.r >
		-Runs .r file from command line


Useful commands:
	rm(list=ls())
		-Removes all objects from workspace
	'<package name>' %in% installed.packages()
		-TRUE if package is installed, FALSE otherwise
Control flow:
	if ( test_expression1) {
		statement1
	} else if ( test_expression2) {
		statement2
	} else if ( test_expression3) {
		statement3
	} else
		statement4
```