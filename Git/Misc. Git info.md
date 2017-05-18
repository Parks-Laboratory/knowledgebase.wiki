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
