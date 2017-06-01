## Condor log files codes
(see http://research.cs.wisc.edu/htcondor/manual/v7.6.2/2_6Managing_Job.html#SECTION00363000000000000000)

<details>
<summary>000: Job submitted</summary>
<pre>
000 (82549230.000.000) 03/03 15:12:32 Job submitted from host: <128.104.100.44:9618?addrs=128.104.100.44-9618+[2607-f388-107c-501-90e2-baff-fe2c-2724]-9618&noUDP&sock=4629_affc_3>
</pre>
</details>

<details>
<summary>001: Job executing</summary>
<pre>
	
		001 (82549230.000.000) 03/03 15:13:33 Job executing on host: <131.225.189.241:64433?CCBID=128.104.100.30:9640%3faddrs%3d128.104.100.30-9640#2895865&addrs=131.225.189.241-64433&noUDP>
</pre>
</details>

<details>
<summary>002: Error in executable</summary>
<pre></pre>
</details>

<details>
<summary>003: Job was checkpointed</summary>
<pre></pre>
</details>

<details>
<summary>004: Job evicted from Machine</summary>
<pre>
		004 (82645550.012.000) 03/17 18:09:56 Job was evicted.
		(0) Job was not checkpointed.
				Usr 0 00:00:04, Sys 0 00:00:12  -  Run Remote Usage
				Usr 0 00:00:00, Sys 0 00:00:00  -  Run Local Usage
		0  -  Run Bytes Sent By Job
		822  -  Run Bytes Received By Job
		Partitionable Resources :    Usage  Request Allocated
		   Cpus                 :                 1         1
		   Disk (KB)            :  1325305  2097152 166513009
		   Memory (MB)          :      156     2000     32303
</pre>
</details>

<details>
<summary>005: Job terminated</summary>
<pre>
		005 (82549230.000.000) 03/03 15:13:48 Job terminated.
			(1) Normal termination (return value 0)
				Usr 0 00:00:07, Sys 0 00:00:01  -  Run Remote Usage
				Usr 0 00:00:00, Sys 0 00:00:00  -  Run Local Usage
				Usr 0 00:00:07, Sys 0 00:00:01  -  Total Remote Usage
				Usr 0 00:00:00, Sys 0 00:00:00  -  Total Local Usage
			999283  -  Run Bytes Sent By Job
			655  -  Run Bytes Received By Job
			999283  -  Total Bytes Sent By Job
			655  -  Total Bytes Received By Job
			Partitionable Resources :    Usage  Request Allocated
			   Cpus                 :                 1         1
			   Disk (KB)            :   925944  4194304  35008281
			   Memory (MB)          :        4     8000      8000
</pre>
</details>

<details>
<summary>006: Image size of job updated</summary>
<pre>
		006 (82549230.000.000) 03/03 15:13:41 Image size of job updated: 40648
			4  -  MemoryUsage of job (MB)
			3736  -  ResidentSetSize of job (KB)
</pre>
</details>

<details>
<summary>007: Exception</summary>
<pre>
		007 (82567314.3993.000) 03/09 12:52:49 Shadow exception!
			Error from slot1_8@spalding10.chtc.wisc.edu: STARTER at 128.104.58.19 failed to receive file /var/lib/condor/execute/slot1/dir_2198784/epistasis.tar.gz: FILETRANSFER:1:non-zero exit(13312) from /usr/libexec/condor/curl_plugin
			0  -  Run Bytes Sent By Job
			0  -  Run Bytes Received By Job
</pre>
</details>

<details>
<summary>008: (not used)</summary>
<pre></pre>
</details>

<details>
<summary>009: Job aborted</summary>
<pre></pre>
</details>

<details>
<summary>010: Job was suspended (execution on node paused)</summary>
<pre></pre>
</details>

<details>
<summary>011: Job was unsuspended (execution resumed on node)</summary>
<pre></pre>
</details>

<details>
<summary>012: Job was held (job was stopped and returned to queue)</summary>
<pre>
		012 (82567314.3993.000) 03/09 12:52:49 Job was held.
			Error from slot1_8@spalding10.chtc.wisc.edu: STARTER at 128.104.58.19 failed to receive file /var/lib/condor/execute/slot1/dir_2198784/epistasis.tar.gz: FILETRANSFER:1:non-zero exit(13312) from /usr/libexec/condor/curl_plugin
			Code 12 Subcode 0
</pre>
</details>

<details>
<summary>013: Job was released (job that was held is re-run)</summary>
<pre>
		013 (82645550.9605.000) 03/18 06:42:19 Job was released.
		The job attribute PeriodicRelease expression '(CurrentTime - EnteredCurrentStatus > 600)' evaluated to TRUE
</pre>
</details>




## Tips:
* to get resource usage, the job must terminate naturally (no errors), so, give it plenty of resources the first time to see how much RAM and disk space it needs, then cut it back on subsequent jobs.