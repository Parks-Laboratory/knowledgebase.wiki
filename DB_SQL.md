<!-- --- title: My page title -->
```
Primary operations:
	SELECT
		Retrieve data from database
		Usage: 	SELECT <column1_name>, <column2_name>
				(or) *  (for all columns)
				FROM <table_name>
				(or) <view_name>

		Inner Join: Select only rows from <left_table> and <right_table> where last condition is true
			SELECT <left_table>.<columnA>, <right_table>.<columnB>,...,<right_table>.<columnZ>
			FROM <left_table>
			INNER JOIN <right_table>
			ON <left_table>.<key_colulmnA> = <right_table>.<key_colulmnB>

		Left Outer-Join (Syntax: LEFT OUTER JOIN): Similar to inner join, but include ALL rows in
			<left_table>. Where <left_table>.<key_colulmnA> has no
			corresponding value in <right_table>, insert NULL for
			all <right_table> columns

		Right Outer-Join (Syntax: RIGHT OUTER JOIN): Converse of Left Outer-Join. Instead, include
			all rows from <right_table>

		Full Outer-Join (Syntax: FULL OUTER JOIN): Union of Left and Right Outer-Joins;
			include all rows, regardless of matching.

	UPDATE
		Modify one or more existing rows
			Can update one or more columns of each row
		Usage:	UPDATE <table_name>
				SET <column1_name> = '<new_value>' 	(w/o WHERE would set all values in <column1_name> to <new_value)
				WHERE <column2_name> = '<value>'	(limits rows affected)
	INSERT
		Create one or more new rows
		Usage: 	INSERT INTO <table_name>
				(<column1_name>, column2_name, column3_name)
				VALUES( 'column1_value', 'column2_value', 'column3_value')
	DELETE
		Remove one or more existing rows
		Usage:	DELETE
				FROM <table_name>	(w/o WHERE, would delete all rows)
				WHERE <column_name> = '<column_value>'

Other:
	Casting, grouping:
		Brackets, []
			Avoid special characters, spaces, punctuation in table names
				Use brackets around name, e.g. [special_char_name], for names with special characters
		Single-quotes, ''
			enclose date and string data-types in single-quotes in filter
	Filtering & conditional logic:
		WHERE
			Comparison operators, <,>,=,<=,>=
			Usage: WHERE <column_name> <operator> <value>
				e.g.SELECT LoginID
					FROM HumanResources.Employee
					WHERE VacationHours >= 40
				e.g.WHERE <column1_name> IS NULL 	(Selects all rows with null value for that column)
			Wildcard, %
				Match part of a field
				Usage: WHERE <column_name> like '%<part_to_match>%'
			Conjunction/Disjunction operators, AND, OR
				Usage: WHERE <column1_name> = <value1> AND <column2_name> = <value2>
	Grouping:
		e.g. (check for duplicate values in a column)
			SELECT <column_name>
			FROM <table_name>
			GROUP BY <column_name>
			HAVING count(*) > 1
	Sorting:
		ORDER BY
			Ascending order (smallest on top)
				Usage: ORDER BY <column_name>
			Descending order
				Usage: ORDER BY <column_name> DESC
			Multiple sorting
				Usage: ORDER BY <column1_name>, <column2_name>
	Views:
		Schema Binding: prevent changes to values that would break a view
			RCLK(<view_name) > Script View as > ALTER to > New Query Editor Window
				Usage: Below line "ALTER VIEW", Enter "WITH SCHEMABINDING"
	Control flow:
		If/else
			IF <some_condition>
				<some_code>
			ELSE
				<some_other_code>
	Stored Procedures:
		Defining a procedure:
			CREATE PROCEDURE <procedure_name>
			@<input_variable_name>	AS <input_variable_type>	(parameters are optional)
			AS
			BEGIN
				<any sequence of lines of valid SQL code>
			END
		Calling existing procedures:
			EXECUTE <procedure_name> <param1_value> 	(parameter may not be required)
	Functions:
		Definition:
			CREATE FUNCTION <function_name>(@<param1_name> AS <param1_type>)
			RETURNS <return_type>
			AS
			BEGIN
				<any sequence of lines of valid SQL code>
			END
		Declaring variables:
			DECLARE @<var_name> AS <var_type>
		Calling Function:
			SELECT 	<function_name>('<param1>')
			(or)	<function_name>(<column_name>)	(for each row, uses value in that column as parameter)
	Misc:
		USE <database_name>, queries only selected database
		SELECT <column_name>, * for all columns
		FROM <table?>
	Create table:
		Use a default cell value:

Procedures:
	Update table by joining it with an existing table:
		UPDATE <a>
		SET <a>.<column_t1> = <b>.<column_t2>
		FROM <table_1> a
			INNER JOIN <table_2> b
			ON <a>.<key> = <b>.<key>
	Add column:
		ALTER TABLE dbo.doc_exa
		ADD column_b VARCHAR(20) NULL

References
	Joins: http://www.sql-join.com/
```
