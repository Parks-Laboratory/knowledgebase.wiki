_**add**_
* stage changes to be committed
  * `git add <file 1> <file 2> ...`

_**branch**_
* create a new branch off of current branch
  * `git branch <new branch name>`
* delete a *local* branch, make sure to merge first
  * `git branch -d <branch>`
* delete a *remote* branch
  * `git push <remote name e.g. origin> delete <remote branch name>`
* rename git branch locally and remotely:
  1. `git branch m old_branch new_branch`         # Rename branch locally
  1. `git push origin :old_branch`                 # Delete the old branch
  1. `git push --set-upstream origin new_branch`   # Push the new branch, set local branch to track the new remote

_**diff**_ - compare working copy to copy in local repository
* compare working copy to copy in remote repo	
  * `git diff origin/master`
* compare 2 commits
  * `git diff <some prefix of commit hash 1> <some prefix of commit hash 2>`
		
_**fetch**_ - udpate local repo with information on commits to remote

_**fork**_
* when using someone else's project as starting point or when making major changes w/o risk of messing things up
	https://help.github.com/articles/forkarepo/

_**merge**_
* `git checkout <parent of branchtobemerged>`
* `git merge <branch to be merged>`
  * troubleshooting:
    * may need to merge parent branch into subbranch instead of other way around

_**pull**_ - request changes made in a childbranch be fetched and merged into parentbranch/remotebranch  
After pulling, there may be conflicting changes, denoted by:
```
<<<<<<< HEAD/parent
line in parent
=======
conflicting line in child
>>>>>>> brancha/child
```
These conflicts must be reconciled and committed before the merge can be completed.

_**rm**_
* keep file, but tell git not to manage it anymore
  * `git rm --cached <file>`
	
_**remote**_
* show remote branches used for fetch and push
  * `git remote -v`
* define a remote repo
  * `git add <new remote name> <URL of git repo>`
* remove a remote repo
  * `git remove <existing remote name> <URL of git repo>`

_**rename**_
* `git rename <old remote name> <new remote name>`

_**revert**_
	e.g. git revert m1 2220a9fb65af1ac1626fe55d532b7ad231ab5734
	not sure what "m1" does, but the bit after that is the SHA for the merge
	that is to be undone (GitHub desktop has a copySHA button for every commit)

_**status**_
	compare uncommited changes to local repository
