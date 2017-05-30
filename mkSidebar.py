import os

# def createsidebar(startpath, sidebar):
# 	for files in os.listdir(startpath):
# 		indent = '\t' * (level)
# 		directory =
# 		if directory != '.':
# 			sidebar.write('{}- {}\n'.format(indent, os.path.basename(root)))
# 			subindent = '\t' * (level + 1)
# 			for f in :
# 				sidebar.write('{}- [[{}]]\n'.format(subindent, f[:-3]))

def createSubHierarchy(root, path, filename):
	# base case: root is file
	if len(path) < 1 or not path[0]:
		return
	# normal case: root is directory
	elif len(path) == 1:
		root[path[0]] = filename
		return

	try:
		newRoot = root[path[0]]
	except KeyError:
		newRoot = root[path[0]] = {}

	createSubHierarchy(newRoot, path[1:], filename)

def writeSubHierarchy(root, sidebar):
	for entry in root:
		subEntry = root[entry]
		# base case: root is file
		if isinstance(subEntry, str):
			sidebar.write('* [[{}]]\n'.format(subEntry))
			print(entry)
		# normal case: root is directory
		else:
			sidebar.write('<details>\n<summary>{}</summary>\n'.format(entry))
			writeSubHierarchy(root[entry], sidebar)
			sidebar.write('<hr></details>\n\n'.format(subEntry))

	# 	print('file')
	# 	return
	# if root is None:
	# 	sidebar.write()
	# 	return
	#

def createHierarchy(startpath):
	root = {}
	for f in os.listdir(startpath):
		createSubHierarchy(root, f.split('_'), os.path.splitext(f)[0])

	print(root)

	sidebar = open('_Sidebar.md', 'w')
	writeSubHierarchy(root, sidebar)
	sidebar.close();


createHierarchy('.')
