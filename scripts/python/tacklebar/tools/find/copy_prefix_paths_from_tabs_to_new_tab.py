import sys, os, inspect
if sys.version_info[0] > 3 or sys.version_info[0] == 3 and sys.version_info[1] >= 4: # >= 3.4
  import importlib.util, importlib.machinery
else:
  import imp

# execute from the script directory
SOURCE_FILE = os.path.normcase(os.path.abspath(inspect.getsourcefile(lambda:0))).replace('\\','/')
SOURCE_DIR = os.path.dirname(SOURCE_FILE)

if 'importlib' in globals():
  npplib_spec = importlib.util.spec_from_loader('npplib', importlib.machinery.SourceFileLoader('npplib', SOURCE_DIR + '/../../libs/npplib.py'))
  npplib = importlib.util.module_from_spec(npplib_spec)
  npplib_spec.loader.exec_module(npplib)
else:
  npplib = imp.load_source('npplib', SOURCE_DIR + '/../../libs/npplib.py')

# inject globals
setattr(npplib, 'SOURCE_FILE', SOURCE_FILE)
setattr(npplib, 'SOURCE_DIR', SOURCE_DIR)
setattr(npplib, 'notepad', notepad)
setattr(npplib, 'editor', editor)
setattr(npplib, 'BUFFERENCODING', BUFFERENCODING)
setattr(npplib, 'FORMATTYPE', FORMATTYPE)

# execute, does not allow header for an empty file path list, does not reactivate current tab at the last
npplib.copy_prefix_paths_from_tabs_to_new_tab(
  True,   # insert_tab_file_path_as_header_comment
  False,  # allow_header_for_empty_path_list
  False,  # use_selection
  True,   # allow_not_selected
  True,   # allow_env_var_prefix
  False,  # allow_expand_env_vars
  False,  # add_file_url_prefix
  False)  # reactive_current_at_last
