git
	continuous integration
		automates testing
		requires changed code to pass tests before they can be merged into branch
	branch
		git branch d <branch>
			to delete branch, make sure to merge first, then push to remove
		git push <remote name e.g. origin> delete <remote branch name>
			delete remote branch
		rename git branch locally and remotely
			git branch m old_branch new_branch         # Rename branch locally
			git push origin :old_branch                 # Delete the old branch
			git push --set-upstream origin new_branch   # Push the new branch, set local branch to track the new remote
	diff
		compare working copy to copy in repository
		git diff origin/master
			compare working copy to copy in remote repo
		git diff <some prefix of commit hash 1> <some prefix of commit hash 2>
			compare 2 commits, can substitute HEAD for hash
	fetch
		udpate local repo with information on commits to remote
	fork
		when using someone else's project as starting point or when
		making major changes w/o risk of messing things up
		https://help.github.com/articles/forkarepo/
	merge
		git checkout <parent of branchtobemerged>
		git merge <branchtobemerged>
		merge into fork
			https://help.github.com/articles/merginganupstreamrepositoryintoyourfork/
			default behavior affects only files that exist in both branches
		Troubleshooting:
			may need to merge parent branch into subbranch instead of other way around
	pull
		request changes made in a childbranch be fetched and
		merged into parentbranch/remotebranch
		after pulling, there may be conflicting changed
		(denoted by:
			<<<<<<< HEAD/parent
			line in parent
			=======
			conflicting line in child
			>>>>>>> brancha/child
		which must be reconciled and committed before the merge can be completed)
	process
		init repo
		branch
		(make changes)
		pull request
		confirm pull request and merge changes in master branch
	protected branch
		cannot be deleted, can't be force-pushed, pull-requests must pass
		continuous integration status check before they can be merged into it
	rm --cached <file>
		keep file, but tell git not to manage it anymore
	remote
		-v
			shows remote branches used for fetch and push
		rename <old remote name> <new remote name>
		add <new remote name> <URL of git repo>
		remove <existing remote name> <URL of git repo>
	revert
		e.g. git revert m1 2220a9fb65af1ac1626fe55d532b7ad231ab5734
		not sure what "m1" does, but the bit after that is the SHA for the merge
		that is to be undone (Github desktop has a copySHA button for every commit)
	status
		compare uncommited changes to local repository

meta:
	git config
		set default editor for commit messages: https://gitscm.com/book/en/v2/CustomizingGitGitConfiguration
			$ git config global core.editor <editor>


	Major benefits
		a single commit can record the changes to multiple files, which makes
		it easier to deal with a change in implementation that affects multiple
		files
	.gitignore
		applies to directory and subdirectories
		specify patterns of files which will be recognized by
		git as files the user does not wish to manage with git
		will only affect files w/ no committed changes


bugs:
	Need to remove all traces of a file from repository. Needed to use when
	had a large tarball that git kept trying to push, even though it was deleted
	in a later commit
		git filter-branch --force --index-filter \
		'git rm --cached --ignore-unmatch PATH/TO/FILE' \
		--prune-empty --tag-name-filter cat -- --all
