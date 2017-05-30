```
Database types:
	Relational vs Dynamic: https://www.mongodb.com/nosql-explained

Configure Server
	Usage: sp_configure [option]
		Show advanced options (more than basic shown by sp_configure [no params])
			sp_configure 'show advanced options', '1';
			RECONFIGURE
		Enable Agent XPs (ie, for Maintenance plans)
			sp_configure 'Agent XPs', 1;
			GO
			RECONFIGURE
			GO
Disk usage:
	Get usage by table:
		Right click on the database
		Navigate to Reports > Standard Reports > Disk Usage By Table
Edit existing table:
	Edit contents: RCLK on <table_name> -> "Edit top 200 rows"
	Edit columns: RCLK on <table_name> 	-> "Design"
Indexes:
	Types:
		Clustered (row-store): at most one per table, this re-structures rows into a B-Tree, ordered by each row's key value
		Non-Clustered (row-store): data stays in heap, but keeps pointers to elements of the data
		Clustered (column-store): Enterprise, Developer editions only. Reduces I/O by compressing data,
			storing data for each column in separate pages
		Non-Clustered (column-store)
	On Views:
		-include "WITH (NOEXPAND)" at end of FROM statement in query to tell query-optimizer to use indexed view
		-include "COUNT_BIG(*) AS CountLines" as SELECT element in view when using Group By clause
		(enables statistics to be gathered, improving performance)
		-data is duplicated from constituent tables
		-must have one clustered-index before adding a non-clustered-index
	Maintenance:
		-Rebuild: "Rebuilding an index drops and re-creates the index.
		This removes fragmentation, reclaims disk space by compacting the pages
		based on the specified or existing fill factor setting, and reorders
		the index rows in contiguous pages."
		-Reorganize: " Reorganizing an index uses minimal system resources.
		It defragments the leaf level of clustered and nonclustered indexes
		on tables and views by physically reordering the leaf-level pages to
		match the logical, left to right, order of the leaf nodes."
New Database:
	Collation: how a query alphabetically sorts the returned list
		CI: case-insenstive, CS: case-sensitive
		AI: accent-insenstive, AS: accent-sensitive
	Recovery model:
		Full (recommended): max info in log file
	Containment type:
		makes moving database files easier
	Automatic:
		Auto Shrink: if running low on
New Table (in database):
	Data Type:
		nvarchar(<num_characters>): choose nvarchar over varchar for greater compatability
	Allow Nulls:
		if blank values should be allowed
Keys:
	Set column as key (e.g. person_id in dbo.people)
	Add new foreign key (e.g. person_id from dbo.people to dbo.orders)
Maintenance Plan:
	Add Backup and Maintenance Cleanup Tasks to Maintenance Plan using wizard
	(Alternatively) CTRL + ALT + x to open Toolbox, from which these subplans
		can be added to an existing maintenance plan
Performance:
	View Execution Plan: select query > ctrl + L
Resources:
	Integration Data Types:	https://msdn.microsoft.com/en-us/library/ms141036.aspx
Rules of thumb:
	-Have SQL server do what it does well, do the rest in your app after receiving query results
	-Keep trips and data returned by query to a minimum by not creating calculated columns in query
Restarting mssms:
	-Right click server in Object Explorer to get options
	-Pause/Resume: disables/enables new connections to server
	-Stop/Start:
	-Restart: may cause dbs to go into Recovery when mssms starts again (≈1hr)
Script Table as:
	CREATE to new editor window:
		Show script for creating the table
Tempdb:
	MSSMS uses this db, and is created afresh each time the server is restarted
Transaction log (.ldf)
	Simple Recovery:
		Setting max size of log file:
			-will cause insertions to fail if more memory is needed, this happened a lot, and
			ultimately the max size was raised back to infinity
		-truncated after every checkpoint, size stays same, but space is reused
		-auto-grows by some set value until max_size is reached
		-transactions will fail if there is insufficient free space and log file is at max_size
	Virtual Log Files (VLFs):


		http://www.sqlskills.com/blogs/paul/important-change-vlf-creation-algorithm-sql-server-2014/
```