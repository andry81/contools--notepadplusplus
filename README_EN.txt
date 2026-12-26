* README_EN.txt
* 2026.12.26
* contools--notepadplusplus

1. DESCRIPTION
2. LICENSE
3. REPOSITORIES
5. DISTRIBUTION
6. INSTALLATION
7. SCRIPTS
8. USAGE
9. SHORTCUTS
10. AUTHOR

-------------------------------------------------------------------------------
1. DESCRIPTION
-------------------------------------------------------------------------------
Set of scripts for the Notepad++ Python Script plugin.

-------------------------------------------------------------------------------
2. LICENSE
-------------------------------------------------------------------------------
The MIT license (see included text file "license.txt" or
https://en.wikipedia.org/wiki/MIT_License)

-------------------------------------------------------------------------------
3. REPOSITORIES
-------------------------------------------------------------------------------
Primary:
  * https://github.com/andry81/contools--notepadplusplus/branches
    https://github.com/andry81/contools--notepadplusplus.git
First mirror:
  * https://sf.net/p/contools/contools--notepadplusplus/ci/master/tree
    https://git.code.sf.net/p/contools/contools--notepadplusplus
Second mirror:
  * https://gitlab.com/andry81/contools-notepadplusplus/-/branches
    https://gitlab.com/andry81/contools-notepadplusplus.git

-------------------------------------------------------------------------------
5. DISTRIBUTION
-------------------------------------------------------------------------------
Catalog of applications, tools, modules and files included in the distribution:

  * Python scripts for Notepad++ `PythonScript` plugin using from `tacklebar`
    project.

-------------------------------------------------------------------------------
6. INSTALLATION
-------------------------------------------------------------------------------

1. Install `PythonScript` plugin within the Notepad++ `Plugins` menu item or
   download the installer from:
     https://github.com/bruderstein/PythonScript/releases

2. Copy scripts into `scripts` sub directory inside the Notepad++ directory:
   `../plugins/Config/PythonScript`.

3. Change the initialization item from the `PythonScript` configuration menu
   item: `Plugins->Python Scripts->Configuration...`:
   From `LAZY` to `ATSTARTUP`

Now each time when the Notepad++ starts it will call to `startup.py` script.

-------------------------------------------------------------------------------
7. SCRIPTS
-------------------------------------------------------------------------------
* `/scripts/python/tacklebar/libs/npplib.py`

  Main library script.

* `/scripts/python/tacklebar/tools/find/copy_prefix_paths_from_tab_to_new_tab.py`

  Script to search the current tab text for file paths and copy them into a
  new tab. The text is prefixed by a comment with the tab file path has
  searched for file paths.

  Examples:

    * With variables prefix:
      https://regex101.com/r/BrmRSP

    * Without variables prefix:
      https://regex101.com/r/tmH0TV

* `/scripts/python/tacklebar/tools/find/copy_prefix_paths_from_tabs_to_new_tab.py`

  Script to search all file tabs text for file paths and copy them into a new
  tab. Each tab file path list is prefixed by a comment with the tab file path
  has searched for file paths.
  Unnamed (new) not saved tabs does not process.

* `/scripts/python/tacklebar/tools/find/copy_bat_prefix_paths_from_tabs_to_new_instance_tabs.py`

  Script to search all file tabs text for Windows Batch prefix paths and copy
  them into a standalone editor instance. Each tab file path list in a new
  instance is prefixed by a comment with the associated tab file path has
  searched for prefix paths.
  Unnamed (new) not saved tabs does not process.

  Examples:

    * https://regex101.com/r/YKcTef

* `/scripts/python/tacklebar/tools/find/open_prefix_paths_from_tab_as_new_instance_tabs.py`

  Script to search the current tab text for file paths and open them in a
  standalone editor instance.
  Unnamed (new) not saved tabs does not process.

* `/scripts/python/tacklebar/tools/merge/merge_prefix_paths_from_tab_to_new_tab.py`

  Script to merge and sort file lines in the current tab text which may contain
  prefix paths into a new tab.
  Variables does not expand, but variable placeholders does trim.
  The new tab has the same encoding and EOL as the expanded tab.

* `/scripts/python/tacklebar/tools/merge/merge_prefix_paths_from_tabs_to_new_instance_tabs.py`

  Script to merge and sort file lines in all file tabs text which may contain
  prefix paths into a new instance tabs.
  Variables does not expand, but variable placeholders does trim.
  The new instance tabs has the same encoding and EOL as the expanded tabs.
  Unnamed (new) not saved tabs does not process.

* `/scripts/python/tacklebar/tools/expand/expand_env_vars_from_tab_to_new_tab.py`

  Script to expand environment variable placeholders in the current tab text
  into a new tab.
  The new tab does auto close if nothing is expanded.
  Only exited not empty variables does expand.
  The new tab has the same encoding and EOL as the expanded tab.

* `/scripts/python/tacklebar/tools/expand/expand_env_vars_from_tabs_to_new_instance_tabs.py`

  Script to expand environment variable placeholders in all file tabs text
  into a new instance tabs and skip those tabs if nothing is expanded in them.
  Only exited not empty variables does expand.
  The new instance tabs has the same encoding and EOL as the expanded tabs.
  Unnamed (new) not saved tabs does not process.

* `/scripts/python/tacklebar/tools/reopen/reopen_all_*files*.py`

  Scripts to workaround the Notepad++ bug:
    `[Feature Request] Language auto detection from simplified session file`:
    https://github.com/notepad-plus-plus/notepad-plus-plus/issues/5844

* `/scripts/python/tacklebar/tools/close/close_not_altered_files.py`
  `/scripts/python/tacklebar/tools/close/close_edited_saved_files.py`
  `/scripts/python/tacklebar/tools/close/close_saved_files.py`
  `/scripts/python/tacklebar/tools/close/close_unnamed_unsaved_tabs.py`

  Scripts to safely close all saved or not altered or altered AND saved files
  or unnamed (new) AND unsaved tabs.

* `/scripts/python/tacklebar/tools/reactivate/reactivate_all_files_*.py`

  Scripts to reactivate all opened files in forward or reversed order.

* `/scripts/python/tacklebar/tools/tabs/toggle_readonly_flag_for_all_tabs.py`

  Script to toggle the inner (tab) Read-Only flag for all opened files.
  Script does not clear a file Read-Only attribute.

* `/scripts/python/tacklebar/tools/tabs/set_readonly_flag_from_all_tab_files.py`
  `/scripts/python/tacklebar/tools/tabs/clear_readonly_flag_from_all_tab_files.py`

  Script to set and clear the both the inner (tab) and the outer (file)
  Read-Only flag from all opened files.
  Both scripts synchronizes the inner and the outer flags.

* `/scripts/python/tacklebar/tools/history/undo_all_files.py`
  `/scripts/python/tacklebar/tools/history/redo_all_files.py`

  Script to undo/redo the history for all opened tab files.
  Useful to undo/redo the replacement action after the `Find and Replace`
  dialog in all opened file tabs.

  Available shortcut to use:
    * Undo: CTRL+ALT-Z (`CTRL-SHIFT-Z` is reserved for the redo)
    * Redo: CTRL+ALT-Y

  CAUTION:
    Script does undo/redo for ALL tabs, even for those, where the action is not
    needed to be done. So it can undo/redo not the last/first the
    `Find and Replace` dialog replacement.
    To avoid the issue you have to open a standalone Notepad++ instance to
    undo/redo only a required set of tabs.

* `/scripts/python/tacklebar/tools/close/close_all_npp_windows.py`

  Script to close all Notepad++ windows including current process instance.

* `/scripts/python/startup.py` -

  Sript to call upon the Notepad++ instance launch.

-------------------------------------------------------------------------------
8. USAGE
-------------------------------------------------------------------------------
Basically, `startup.py` will automatically call upon start of each Notepad++
instance.
All other scripts can be directly used from the Notepad++ Plugins menu.

Examples of the Notepad++ extra command line:

>
notepad++.exe -nosession -multiInst -z -from_utf16 -z --open_from_file_list -z "<utf-16-with-bom-paths-list-file>"

>
notepad++.exe -nosession -multiInst -z -from_utf16le -z --open_from_file_list -z "<utf-16le-without-bom-paths-list-file>"

Additional command line arguments:

`-z --show_console_on_empty_open`

  Shows `PythonScript` plugin console if no succeeded paths is opened.
  Has no effect in the append mode in case of a not in place open.

`-z --remove_file_list_after_open -z <file-list>`

  Remove the file list after all paths in it is opened.

`-z --remove_dir_on_exit -z <dir>`

  Remove the directory on exit.
  Does remove in order as seen on the command line.

`-z --open_short_path_if_gt_limit -z 258`

  Translates each path into a short DOS path if greater than the limit.
  Can workaround long path files open, which Notepad++ does not support.

  See the related long path issue:
    `Can not open long path files` :
    https://github.com/notepad-plus-plus/notepad-plus-plus/issues/9181

  NOTE:
    The Short File Names (SFN) generation must be explicitly enabled in the
    Windows file system before a file or a directory creation.
    See the `fsutil 8dot3name ...` command for the details.

`-z -append`

  Append mode.
  Runs Notepad++ instance to either open the files from a list in place or
  delegate files to open them in an already running Notepad++ process.
  If a Notepad++ instance already has been running and has no `-multiInst`
  parameter on the command line (shared instance), then the files delegates to
  open into that instance. After that the being launched instance does auto
  close.
  If there is no Notepad++ instance without `-multiInst` parameter on the
  command line (not shared instance), then the files does open in place.

`-z -restore_if_open_inplace`

  Has meaning in the append mode.
  If there were no shared instances without `-multiInst` on the command line,
  then the Notepad++ does restore the window show state (unminimizes) before
  open in place.
  Useful in case when the user want to hide the window blinking.

`-z --child_cmdline_len_limit -z 4096`

  Has meaning in the append mode and if `-z -append_by_child_instance` is used.
  Reduces the maximum command line length limit per child instance which is
  32767 as by default.
  In case of a delegated open the launched Notepad++ instance builds each
  command line until this limit and only after runs it.
  To append each file by a separate child Notepad++ process you can set it to
  1.

`-z -append_by_child_instance`

  Has meaning in the append mode.
  By default file open delegation made through the `WM_COPYDATA` +
  `COPYDATA_FILENAMESW` message as a most reliable. To replace it by a child
  process method use this option.

`-z -no_activate_after_append`

  Does not activate the Notepad++ instance main window in case of delegated
  open in the append mode.
  Useful to avoid window focus change after append.

`-z -no_exit_after_append`

  Does not auto close the launched Notepad++ instance in case of delegated open
  in the append mode.
  Useful to debug the launched instance on the Python errors from the builtin
  console.

For the rest options see the `npplib.py` script file.

-------------------------------------------------------------------------------
9. SHORTCUTS
-------------------------------------------------------------------------------
The Notepad++ has no functionality to add a shortcut at the moment and only
can modify the existing one.
You can use a plugin to add the functionality. The `PythonScript` plugin still
can do this.

See details:
  https://community.notepad-plus-plus.org/post/28150
  https://community.notepad-plus-plus.org/topic/14703/run-python-script-pythonscript-plugin-with-a-shortcut/3

NOTE:
  You must restart the Notepad++ to apply the modified shortcuts in the
  Shortcut Mapper.

-------------------------------------------------------------------------------
10. AUTHOR
-------------------------------------------------------------------------------
Andrey Dibrov (andry at inbox dot ru)
