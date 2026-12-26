from __future__ import print_function

def import_internals(name):
  match name:
    case 'MutableSet':
      if 'MutableSet' not in globals():
        global MutableSet
        from collections.abc import MutableSet

    case 'CaseInsensitiveSet':
      import_internals('MutableSet')

      if 'CaseInsensitiveSet' not in globals():
        global CaseInsensitiveSet
        class CaseInsensitiveSet(MutableSet):

          def __init__(self, iterable=()):
            # Maps casefolded key -> original string
            self._data = {}
            for item in iterable:
              self.add(item)

          def _norm(self, value):
            return value.casefold() if isinstance(value, str) else value

          def __contains__(self, value):
            return self._norm(value) in self._data

          def __iter__(self):
            return iter(self._data.values())

          def __len__(self):
            return len(self._data)

          def add(self, value):
            key = self._norm(value)
            # Keep the first-seen casing; remove this check to overwrite with newest
            if key not in self._data:
              self._data[key] = value

          def discard(self, value):
            self._data.pop(self._norm(value), None)

          def __repr__(self):
            return f"{self.__class__.__name__}({list(self._data.values())!r})"

def get_char_nothrow(str, index):
  return str[index] if 0 <= abs(index) < len(str) else None

def to_lf(str):
  return str.replace('\r\n', '\n').replace('\r', '\n')

def get_encoding_str(bufenc, default_str):
  # CAUTION: BOM bytes must be written explicitly
  enum2str = {
    BUFFERENCODING.ANSI:          'ansi',
    BUFFERENCODING.ENC8BIT:       'ansi',
    BUFFERENCODING.COOKIE:        'utf-8', # Also covers specific Character Sets (e.g., Windows-1251)
    BUFFERENCODING.UTF8:          'utf-8',
    BUFFERENCODING.UTF8_NOBOM:    'utf-8',
    BUFFERENCODING.UCS2BE:        'utf-16be',
    BUFFERENCODING.UCS2BE_NOBOM:  'utf-16be',
    BUFFERENCODING.UCS2LE:        'utf-16le',
    BUFFERENCODING.UCS2LE_NOBOM:  'utf-16le',
  }

  return enum2str.get(bufenc, default_str)
  
def has_encoding_bom(bufenc):
  bomenc = (
    BUFFERENCODING.UTF8,
    BUFFERENCODING.UCS2BE,
    BUFFERENCODING.UCS2LE,
  )

  return True if bufenc in bomenc else False

def get_bom_bytes(bufenc):
  global codecs
  import codecs

  enum2bytes = {
    BUFFERENCODING.UTF8:    codecs.BOM_UTF8,
    BUFFERENCODING.UCS2BE:  codecs.BOM_UTF16_BE,
    BUFFERENCODING.UCS2LE:  codecs.BOM_UTF16_LE,
  }

  return enum2bytes.get(bufenc, bytes())

# NOTE:
#   DOES NOT toggle a file attribute
def toggle_readonly_flag_for_all_tabs(reactivate_reversed = True):
  print('toggle_readonly_flag_for_all_tabs:')
  print('  - reactivate_reversed: ' + str(reactivate_reversed))

  all_files = notepad.getFiles()
  active_file = notepad.getCurrentFilename()

  num_toggled = 0

  if reactivate_reversed:
    file_index = len(all_files)

    for f in reversed(all_files):
      file_index -= 1
      print('  [{}] {}'.format(file_index, f))
      notepad.activateFile(f[0])
      notepad.menuCommand(MENUCOMMAND.EDIT_SETREADONLY) # CAUTION: works as a tab toggle, DOES NOT toggle a file attribute
      num_toggled += 1
  else:
    file_index = 0

    for f in all_files:
      file_index += 1
      print('  [{}] {}'.format(file_index, f))
      notepad.activateFile(f[0])
      notepad.menuCommand(MENUCOMMAND.EDIT_SETREADONLY) # CAUTION: works as a tab toggle, DOES NOT toggle a file attribute
      num_toggled += 1

  notepad.activateFile(active_file)

  print()
  print('* Number of toggled tabs: '+ str(num_toggled))
  print()

# NOTE:
#   Does clear the read only state of a tab and make sure the file attribute is synchronized with it.
#   Tested on Notepad++ x64 v8.9.6.4, PythonScript v3.0.20.0
def clear_readonly_flag_from_all_tab_files(reactivate_reversed = True):
  print('clear_readonly_flag_from_all_files:')
  print('  - reactivate_reversed: ' + str(reactivate_reversed))

  global os, stat
  import os, stat

  all_files = notepad.getFiles()
  active_file = notepad.getCurrentFilename()

  num_cleared = 0

  if reactivate_reversed:
    file_index = len(all_files)

    for f in reversed(all_files):
      file_index -= 1
      print('  [{}] {}'.format(file_index, f))
      notepad.activateFile(f[0])
      # CAUTION: disables `MENUCOMMAND.EDIT_SETREADONLY` menu item for the toggle if a file has the read only attribute
      if os.stat(f[0]).st_file_attributes & stat.FILE_ATTRIBUTE_READONLY:
        notepad.menuCommand(MENUCOMMAND.EDIT_CLEARREADONLY) # CAUTION: works as a file toggle, DOES toggle a file attribute
      if editor.getReadOnly(): # CAUTION: additionally reads a file read only attribute
        notepad.menuCommand(MENUCOMMAND.EDIT_SETREADONLY)   # CAUTION: works as a tab toggle, DOES NOT toggle a file attribute
      num_cleared += 1
  else:
    file_index = 0

    for f in all_files:
      file_index += 1
      print('  [{}] {}'.format(file_index, f))
      notepad.activateFile(f[0])
      # CAUTION: disables `MENUCOMMAND.EDIT_SETREADONLY` menu item for the toggle if a file has the read only attribute
      if os.stat(f[0]).st_file_attributes & stat.FILE_ATTRIBUTE_READONLY:
        notepad.menuCommand(MENUCOMMAND.EDIT_CLEARREADONLY) # CAUTION: works as a file toggle, DOES toggle a file attribute
      if editor.getReadOnly(): # CAUTION: additionally reads a file read only attribute
        notepad.menuCommand(MENUCOMMAND.EDIT_SETREADONLY)   # CAUTION: works as a tab toggle, DOES NOT toggle a file attribute
      num_cleared += 1

  notepad.activateFile(active_file)

  print()
  print('* Number of cleared tabs: ' + str(num_cleared))
  print()

# NOTE:
#   Does set the read only state of a tab and make sure the file attribute is synchronized with it.
#   Tested on Notepad++ x64 v8.9.6.4, PythonScript v3.0.20.0
def set_readonly_flag_from_all_tab_files(reactivate_reversed = True):
  print('set_readonly_flag_from_all_tab_files:')
  print('  - reactivate_reversed: ' + str(reactivate_reversed))

  global os, stat
  import os, stat

  all_files = notepad.getFiles()
  active_file = notepad.getCurrentFilename()

  num_set = 0

  if reactivate_reversed:
    file_index = len(all_files)

    for f in reversed(all_files):
      file_index -= 1
      print('  [{}] {}'.format(file_index, f))
      notepad.activateFile(f[0])
      has_file_readonly_attr = os.stat(f[0]).st_file_attributes & stat.FILE_ATTRIBUTE_READONLY
      # CAUTION: disables `MENUCOMMAND.EDIT_SETREADONLY` menu item for the toggle if a file has the read only attribute
      if has_file_readonly_attr:
        notepad.menuCommand(MENUCOMMAND.EDIT_CLEARREADONLY) # CAUTION: works as a file toggle, DOES toggle a file attribute
      if not editor.getReadOnly(): # CAUTION: additionally reads a file read only attribute
        notepad.menuCommand(MENUCOMMAND.EDIT_SETREADONLY)   # CAUTION: works as a tab toggle, DOES NOT toggle a file attribute
      if has_file_readonly_attr:
        notepad.menuCommand(MENUCOMMAND.EDIT_CLEARREADONLY) # CAUTION: works as a file toggle, DOES toggle a file attribute
      else:
        notepad.menuCommand(MENUCOMMAND.EDIT_CLEARREADONLY) # CAUTION: works as a file toggle, DOES toggle a file attribute
      num_set += 1
  else:
    file_index = 0

    for f in all_files:
      file_index += 1
      print('  [{}] {}'.format(file_index, f))
      notepad.activateFile(f[0])
      has_file_readonly_attr = os.stat(f[0]).st_file_attributes & stat.FILE_ATTRIBUTE_READONLY
      # CAUTION: disables `MENUCOMMAND.EDIT_SETREADONLY` menu item for the toggle if a file has the read only attribute
      if has_file_readonly_attr:
        notepad.menuCommand(MENUCOMMAND.EDIT_CLEARREADONLY) # CAUTION: works as a file toggle, DOES toggle a file attribute
      if not editor.getReadOnly(): # CAUTION: additionally reads a file read only attribute
        notepad.menuCommand(MENUCOMMAND.EDIT_SETREADONLY)   # CAUTION: works as a tab toggle, DOES NOT toggle a file attribute
      if has_file_readonly_attr:
        notepad.menuCommand(MENUCOMMAND.EDIT_CLEARREADONLY) # CAUTION: works as a file toggle, DOES toggle a file attribute
      else:
        notepad.menuCommand(MENUCOMMAND.EDIT_CLEARREADONLY) # CAUTION: works as a file toggle, DOES toggle a file attribute
      num_set += 1

  notepad.activateFile(active_file)

  print()
  print('* Number of set tabs and files: ' + str(num_set))
  print()

def reactivate_all_files(reactivate_reversed = True, reactive_current_at_last = False):
  print('reactivate_all_files:')
  print('  - reactivate_reversed: ' + str(reactivate_reversed))

  all_files = list(notepad.getFiles())
  active_file = notepad.getCurrentFilename()

  num_reopened = 0

  if reactivate_reversed:
    for f in reversed(all_files):
      notepad.activateFile(f[0])
      num_reopened += 1
  else:
    for f in all_files:
      notepad.activateFile(f[0])
      num_reopened += 1

  if reactive_current_at_last:
    notepad.activateFile(active_file)

  print()
  print('* Number of activated paths: ' + str(num_reopened))
  print()

# NOTE:
#   `reactivate_reversed = False` - forward activation order
#   `allow_unsaved = True` - where has an unsaved modification
#   `allow_edited = True` - where an undo or redo list is not empty
#
def reopen_files(reactivate_reversed, allow_unsaved, allow_edited):
  print('reopen_files:')
  print('  - reactivate_reversed: ' + str(reactivate_reversed))
  print('  - allow_unsaved:       ' + str(allow_unsaved))
  print('  - allow_edited:        ' + str(allow_edited))

  all_files = list(notepad.getFiles())
  active_file = notepad.getCurrentFilename()

  if (allow_unsaved and allow_edited):
    notepad.saveAllFiles()
    notepad.closeAll()

  num_reopened = 0
  num_skipped = 0
  file_index = 0

  if (allow_unsaved and allow_edited):
    for f in all_files:
      print('  [{}] {}'.format(file_index, f[0]))
      notepad.open(f[0])
      num_reopened += 1
      file_index += 1
  else:
    # loop with tabs reactivation to call functions
    for f in all_files:
      notepad.activateFile(f[0])
      is_modified = editor.getModify()
      can_undo = editor.canUndo()
      can_redo = editor.canRedo()
      if (allow_unsaved or not is_modified) and (allow_edited or (not can_undo and not can_redo)):
        print('  [{}] (reopened)        {}'.format(file_index, f[0]))
        notepad.close()
        notepad.open(f[0])
        num_reopened += 1
      else:
        print('  [{}] {}{} {}'.format(file_index,
          ('[unsaved]' if is_modified else '         '),
          ('[edited]' if can_undo or can_redo else '        '),
          f[0]))
        num_skipped += 1

      file_index += 1

  if (allow_unsaved and allow_edited):
    if reactivate_reversed:
      for f in reversed(all_files):
        notepad.activateFile(f[0])
  else:
    # have to reactivate again
    all_files = list(notepad.getFiles())

    if not reactivate_reversed:
      for f in all_files:
        notepad.activateFile(f[0])
    else:
      for f in reversed(all_files):
        notepad.activateFile(f[0])

  notepad.activateFile(active_file)

  print()
  print('* Number of reopened paths: ' + str(num_reopened))
  print('* Number of skipped paths:  ' + str(num_skipped))
  print()

# not altered - not modified (but may be saved) and not edited
def reopen_all_not_altered_files(reactivate_reversed = True):
  return reopen_files(reactivate_reversed, False, False)

# can be edited, but not modified (has no unsaved changes)
def reopen_all_saved_files(reactivate_reversed = True):
  return reopen_files(reactivate_reversed, False, True)

def close_tabs(reactivate_reversed, allow_unnamed, allow_unsaved, allow_edited, only_unnamed, only_edited):
  print('close_tabs:')
  print('  - reactivate_reversed: ' + str(reactivate_reversed))
  print('  - allow_unnamed:       ' + str(allow_unnamed))
  print('  - allow_unsaved:       ' + str(allow_unsaved))
  print('  - allow_edited:        ' + str(allow_edited))
  print('  - only_unnamed:        ' + str(only_unnamed))
  print('  - only_edited:         ' + str(only_edited))

  global os
  import os

  all_files = list(notepad.getFiles())
  active_file = notepad.getCurrentFilename()

  num_attempted = 0
  num_skipped = 0
  file_index = 0

  for f in all_files:
    file_path = f[0]

    notepad.activateFile(file_path)

    is_named = os.path.isfile(file_path)  # if a tab is a file opened or a new tab which is saved to a file
    is_modified = editor.getModify()      # has unsaved changes
    can_undo = editor.canUndo()           # has history, then is edited
    can_redo = editor.canRedo()
    if (allow_unnamed and not only_unnamed or not only_unnamed and is_named or only_unnamed and not is_named) and \
       (allow_unsaved or not is_modified) and \
       (allow_edited and not only_edited or not only_edited and not can_undo and not can_redo or only_edited and (can_undo or can_redo)):
      print('  [{}] (closed)                   {}'.format(file_index, f[0]))
      if allow_unnamed and allow_unsaved and only_unnamed: # suppress save request ONLY for initially unnamed tabs
        editor.setSavePoint()
      notepad.close()
      num_attempted += 1
    else:
      print('  [{}] {}{}{} {}'.format(file_index,
        ('[unsaved]' if is_modified else '         '),
        ('[edited]' if can_undo or can_redo else '        '),
        ('[unnamed]' if not is_named else '         '),
        f[0]))
      num_skipped += 1

    file_index += 1

  # have to reactivate again
  all_files = list(notepad.getFiles())

  if not reactivate_reversed:
    for f in all_files:
      notepad.activateFile(f[0])
  else:
    for f in reversed(all_files):
      notepad.activateFile(f[0])

  notepad.activateFile(active_file)

  print()
  print('* Number of attempted paths: ' + str(num_attempted))
  print('* Number of skipped paths:   ' + str(num_skipped))
  print()

# not altered - named, not modified (but may be saved) and not edited
def close_not_altered_files(reactivate_reversed = True):
  return close_tabs(reactivate_reversed, False, False, False, False, False)

# must be named, edited AND not modified (has no unsaved changes)
def close_edited_saved_files(reactivate_reversed = True):
  return close_tabs(reactivate_reversed, False, False, True, False, True)

# must be named, can be edited, but not modified (has no unsaved changes)
def close_saved_files(reactivate_reversed = True):
  return close_tabs(reactivate_reversed, False, False, True, False, False)

# must be unnamed AND unsaved, can be modified
def close_unnamed_unsaved_tabs(reactivate_reversed = True):
  return close_tabs(reactivate_reversed, True, True, True, True, False)

def undo_all_files(reversed_order = True):
  print('undo_all_files:')
  print('  - reversed_order: ' + str(reversed_order))

  all_files = list(notepad.getFiles())
  active_file = notepad.getCurrentFilename()

  num_undo = 0

  if reversed_order:
    for f in reversed(all_files):
      notepad.activateFile(f[0])
      if editor.canUndo():
        print('  [{}] {}'.format(num_undo, f[0]))
        editor.undo()
        num_undo += 1
  else:
    for f in all_files:
      notepad.activateFile(f[0])
      if editor.canUndo():
        print('  [{}] {}'.format(num_undo, f[0]))
        editor.undo()
        num_undo += 1

  notepad.activateFile(active_file)

  print()
  print('* Number of undo paths: ' + str(num_undo))
  print()

def redo_all_files(reversed_order = True):
  print('redo_all_files:')
  print('  - reversed_order: ' + str(reversed_order))

  all_files = list(notepad.getFiles())
  active_file = notepad.getCurrentFilename()

  num_redo = 0

  if reversed_order:
    for f in reversed(all_files):
      notepad.activateFile(f[0])
      if editor.canRedo():
        print('  [{}] {}'.format(num_redo, f[0]))
        editor.redo()
        num_redo += 1
  else:
    for f in all_files:
      notepad.activateFile(f[0])
      if editor.canRedo():
        print('  [{}] {}'.format(num_redo, f[0]))
        editor.redo()
        num_redo += 1

  notepad.activateFile(active_file)

  print()
  print('* Number of redo paths: ' + str(num_redo))
  print()

class EnumNppWindows:
  notepadpp_hwnd = None
  not_multiinst_wnd_list = [] # list of Notepad++ instances w/o `-multiInst` option
  not_multiinst_pid_list = []
  multiinst_wnd_list = []     # list of Notepad++ instances w/ `-multiInst` option
  multiinst_pid_list = []

def enum_notepadpp_windows(enum_npp_windows_out):
  global os, psutil, ctypes, wintypes
  import os, psutil, ctypes
  from ctypes import wintypes

  class InParams:
    current_pid = 0

  kernel32 = ctypes.windll.kernel32
  user32 = ctypes.windll.user32

  WNDENUMPROC = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)
  SW_RESTORE = wintypes.DWORD(9)

  kernel32.GetCurrentProcessId.restype = wintypes.DWORD
  kernel32.GetCurrentProcessId.argtypes = []

  user32.EnumWindows.restype = wintypes.BOOL
  user32.EnumWindows.argtypes = [
    WNDENUMPROC,      # [in] WNDENUMPROC lpEnumFunc,
    wintypes.LPARAM   # [in] LPARAM      lParam
  ]

  user32.GetClassNameW.restype = ctypes.c_int
  user32.GetClassNameW.argtypes = [
    wintypes.HWND,    # [in]  HWND   hWnd,
    wintypes.LPWSTR,  # [out] LPWSTR lpClassName,
    ctypes.c_int      # [in]  int    nMaxCount
  ]

  in_params = InParams()

  in_params.current_pid = kernel32.GetCurrentProcessId()
  process_id = wintypes.DWORD()

  wnd_class_name_buf_size = 256
  wnd_class_name_buf = ctypes.create_unicode_buffer(256)

  def enum_notepadpp_windows(hwnd, lparam):
    user32.GetClassNameW(hwnd, wnd_class_name_buf, wnd_class_name_buf_size)
    #wnd_class_name_buf[255] = 0 # string terminator character in case of truncation
    if u'Notepad++' in wnd_class_name_buf.value:
      user32.GetWindowThreadProcessId(hwnd, ctypes.byref(process_id))
      if process_id.value == in_params.current_pid:
        enum_npp_windows_out.notepadpp_hwnd = hwnd
      else:
        cmdline_list = psutil.Process(process_id.value).cmdline()

        is_not_multi_instance = True
        next_arg_ignore = False

        # filter out all `-z` parameters to leave only Notepad++ built in parameters except several specific
        for arg in cmdline_list:
          if next_arg_ignore:
            next_arg_ignore = False
            continue

          if arg == '-z':
            next_arg_ignore = True
            continue

          if arg == '-multiInst':
            is_not_multi_instance = False
            break

        if is_not_multi_instance:
          enum_npp_windows_out.not_multiinst_wnd_list.append(hwnd)
          enum_npp_windows_out.not_multiinst_pid_list.append(process_id.value)
        else:
          enum_npp_windows_out.multiinst_wnd_list.append(hwnd)
          enum_npp_windows_out.multiinst_pid_list.append(process_id.value)

    return True # continue enumerating

  user32.EnumWindows(WNDENUMPROC(enum_notepadpp_windows), 0)

  print('enum_notepadpp_windows:')
  print('  - pid: ' + str(in_params.current_pid))
  print('  - not multi (shared) instances: ' + str(enum_npp_windows_out.not_multiinst_pid_list))
  print('  - multi (not shared) instances: ' + str(enum_npp_windows_out.multiinst_pid_list))

def process_extra_command_line():
  print('process_extra_command_line:')

  global sys, os, io, shlex, shutil, ctypes, wintypes
  import sys, os, io, shlex, shutil, ctypes
  from ctypes import wintypes

  open_from_file_list_path = ''
  show_console_on_empty_open = False
  remove_file_list_after_open = False
  dirs_to_remove_on_exit = []

  try:
    cmdline_list = shlex.split(notepad.getCommandLine())

    from_utf8 = False
    from_utf16 = False
    from_utf16le = False
    from_utf16be = False

    next_arg_is_file_list_path = False
    next_arg_is_dir_to_remove_on_exit = False

    open_path_len_limit = 0 # open as is
    next_arg_is_open_path_limit = False

    child_cmdline_len_limit = 32767 # use default limit - 32767
    next_arg_is_child_cmdline_len_limit = False

    chdir_path = ''
    next_arg_is_chdir_path = False

    do_append = False
    do_append_by_child_instance = False
    do_reopen_all_files = False
    allow_reopen_unsaved_files = False
    allow_reopen_edited_files = False # can undo or redo
    do_restore_if_open_inplace = False

    is_multi_instance = False

    no_activate_after_append = False
    no_exit_after_append = False

    is_launcher = False

    # to debug purposes
    is_debug = False

    for arg in cmdline_list:
      if arg == '-z':
        continue

      if next_arg_is_file_list_path:
        open_from_file_list_path = str(arg)
        next_arg_is_file_list_path = False
      elif next_arg_is_dir_to_remove_on_exit:
        dirs_to_remove_on_exit.append(str(arg))
        next_arg_is_dir_to_remove_on_exit = False
      elif next_arg_is_chdir_path:
        chdir_path = str(arg)
        next_arg_is_chdir_path = False
        print('--chdir ' + str(chdir_path))
      elif next_arg_is_open_path_limit:
        open_path_len_limit = max(int(arg), 255) # 255 is built in minimum
        next_arg_is_open_path_limit = False
        print('--open_short_path_if_gt_limit ' + str(open_path_len_limit))
      elif next_arg_is_child_cmdline_len_limit:
        # 1 is built in minimum, means: use one file to open per each child Notepad++ command line
        # 32767 is built in maximum for Win32 CreateProcess
        child_cmdline_len_limit = min(max(int(arg), 1), 32767)
        next_arg_is_child_cmdline_len_limit = False
        print('--child_cmdline_len_limit ' + str(child_cmdline_len_limit))
      else:
        if arg == '-from_utf8':
          from_utf8 = True
          print(arg)
        elif arg == '-from_utf16':
          from_utf16 = True
          print(arg)
        elif arg == '-from_utf16le':
          from_utf16le = True
          print(arg)
        elif arg == '-from_utf16be':
          from_utf16be = True
          print(arg)
        elif arg == '--open_from_file_list':
          next_arg_is_file_list_path = True
        elif arg == '--show_console_on_empty_open':
          show_console_on_empty_open = True
        elif arg == '--remove_file_list_after_open':
          remove_file_list_after_open = True
        elif arg == '--remove_dir_on_exit':
          next_arg_is_dir_to_remove_on_exit = True
        elif arg == '--open_short_path_if_gt_limit':
          next_arg_is_open_path_limit = True
        elif arg == '--child_cmdline_len_limit':
          next_arg_is_child_cmdline_len_limit = True
        elif arg == '--chdir':
          next_arg_is_chdir_path = True
        elif arg == '-reopen_all_files':
          do_reopen_all_files = True
          print(arg)
        elif arg == '-allow_reopen_unsaved_files':
          allow_reopen_unsaved_files = True
          print(arg)
        elif arg == '-allow_reopen_edited_files':
          allow_reopen_edited_files = True
          print(arg)
        elif arg == '-restore_if_open_inplace':
          do_restore_if_open_inplace = True
          print(arg)
        elif arg == '-append':
          do_append = True
          print(arg)
        elif arg == '-append_by_child_instance':
          do_append_by_child_instance = True
          print(arg)
        elif arg == '-multiInst':
          is_multi_instance = True
          print(arg)
        elif arg == '-no_activate_after_append':
          no_activate_after_append = True
          print(arg)
        elif arg == '-no_exit_after_append':
          no_exit_after_append = True
          print(arg)
        elif arg == '-launcher':
          is_launcher = True
          print(arg)
        elif arg == '-debug':
          is_debug = True
          print(arg)

    #if is_debug:
    #  pass

    #if is_launcher:
    #  pass

    # append and restore has meaning ONLY in multi-instance mode
    if not is_multi_instance:
      do_append = False
      do_restore_if_open_inplace = False
    # restore has meaning ONLY in the minimized show state used in the append mode
    elif not do_append:
      do_restore_if_open_inplace = False

    num_processed_paths = 0
    num_success_paths = 0

    # True  - open files in current Notepad++ instance
    # False - open files in another Notepad++ instance
    do_open_inplace = True

    if chdir_path:
      os.chdir(chdir_path)
      print('--chdir: ' + chdir_path)

    if open_from_file_list_path:
      # construct child command line
      if do_append:
        enum_npp_windows = EnumNppWindows()

        # enumerate Notepad++ instances as stand alone windows
        enum_notepadpp_windows(enum_npp_windows)

        if do_restore_if_open_inplace:
          if enum_npp_windows.notepadpp_hwnd and not len(enum_npp_windows.not_multiinst_pid_list): # open in place
            print('  - instance restored')
            user32.ShowWindow(enum_npp_windows.notepadpp_hwnd, SW_RESTORE)
          else:
            print('  - instance NOT restored')

        if len(enum_npp_windows.not_multiinst_pid_list):
          do_open_inplace = False

          append_cmdline_file_list = list()

          if do_append_by_child_instance:
            # prepare child Notepad++ command line to pass all being opened files into it to append to existing Notepad++ instance (except this instance)
            child_cmdline_prefix_list = list()

            next_arg_ignore = False

            # filter out all `-z` parameters to leave only Notepad++ built in parameters except several specific
            for arg in cmdline_list:
              if next_arg_ignore:
                next_arg_ignore = False
                continue

              if arg == '-z':
                next_arg_ignore = True
                continue

              if arg == '-nosession':
                continue
              if arg == '-multiInst':
                continue

              child_cmdline_prefix_list.append(arg)

      print('--open_from_file_list:')

      with open(open_from_file_list_path, 'rb') as file_list: # CAUTION: binary mode is required to correctly decode string into `utf-8` below
        file_content = file_list.read()

      # CAUTION:
      #   Do decode with explicitly stated encoding to avoid the error:
      #   `UnicodeDecodeError: 'charmap' codec can't decode byte ... in position ...: character maps to <undefined>`
      #   (see details: https://stackoverflow.com/questions/27453879/unicode-decode-error-how-to-skip-invalid-characters/27454001#27454001)
      #
      recode_to_utf8 = False
      if from_utf8:
        file_content_decoded = file_content.decode('utf-8', errors = 'ignore')
        recode_to_utf8 = True
      elif from_utf16:
        file_content_decoded = file_content.decode('utf-16', errors = 'ignore')
        recode_to_utf8 = True
      elif from_utf16le:
        file_content_decoded = file_content.decode('utf-16-le', errors = 'ignore')
        recode_to_utf8 = True
      elif from_utf16be:
        file_content_decoded = file_content.decode('utf-16-be', errors = 'ignore')
        recode_to_utf8 = True
      else:
        file_content_decoded = file_content.decode('mbcs', errors = 'ignore')

      # To iterate over lines instead chars.
      # (see details: https://stackoverflow.com/questions/3054604/iterate-over-the-lines-of-a-string/3054898#3054898)
      file_strings = io.StringIO(file_content_decoded)

      # CAUTION:
      #   The `win32api.GetShortPathName` awaits ascii format and unicode variant is not implemented in Python 2.7.
      #   So we must use `ctype` module to directly call `GetShortPathNameW` instead.
      #
      #   For details:
      #     https://mail.python.org/pipermail/python-win32/2006-May/004697.html
      #
      #        John Machin irta:
      #     >     According to my reading of the source, the function you have called
      #     >     expects an 8-bit string.
      #     >     ====
      #     >     static PyObject *
      #     >     PyGetShortPathName(PyObject * self, PyObject * args)
      #     >     {
      #     >         char *path;
      #     >         if (!PyArg_ParseTuple(args, "s:GetShortPathName", &path))
      #     >     ====
      #     >     If it is given Unicode, PyArg_ParseTuple will attempt to encode it
      #     >     using the default encoding (ascii). Splat.
      #     >
      #     >     Looks like you need a GetShortPathNameW() but it's not implemented.
      #     >     ...
      #     >
      #     >     Another thought: try using ctypes.
      #     >

      file_path_unc_prefix = u'\\\\?\\' # a constant

      if open_path_len_limit > 0:
        kernel32 = ctypes.windll.kernel32

        kernel32.GetShortPathNameW.restype = wintypes.DWORD
        kernel32.GetShortPathNameW.argtypes = [
            wintypes.LPCWSTR,# [in]  LPCWSTR lpszLongPath,
            wintypes.LPWSTR, # [out] LPWSTR  lpszShortPath,
            wintypes.DWORD   # [in]  DWORD   cchBuffer
        ]

      for line in file_strings:
        file_path = line.strip()
        if file_path:
          file_path_decoded = file_path
          # python 2 only
          if sys.version_info[0] < 3:
            if recode_to_utf8:
              file_path = file_path_decoded.encode('utf-8', errors = 'ignore')
          print('  [{}] ({}) {}'.format(num_processed_paths, len(file_path), file_path))

          # 0 or >= 255 - built in minimum
          do_open_as_is = True if not open_path_len_limit or open_path_len_limit >= len(file_path) else False

          if do_open_as_is:
            if do_open_inplace:
              if os.path.isfile(file_path):
                notepad.open(file_path)

                if notepad.getCurrentFilename() == file_path:
                  num_success_paths += 1
                else:
                  print("    - error: path is not opened.")
              else:
                print("    - error: path does not exist.")
            else:
              append_cmdline_file_list.append(file_path)
              num_success_paths += 1
          else:
            file_path_unc = file_path_unc_prefix + file_path_decoded

            file_path_short_buf_size = len(file_path_unc) + 1 # in characters
            file_path_short_buf = ctypes.create_unicode_buffer(file_path_short_buf_size) # plus terminator character

            if kernel32.GetShortPathNameW(file_path_unc, file_path_short_buf, file_path_short_buf_size):
              file_path = str(file_path_short_buf.value)

              print('    - ({}) {}'.format(len(file_path), file_path))

              if do_open_inplace:
                if os.path.isfile(str(file_path_short_buf.value)):
                  notepad.open(str(file_path_short_buf.value))

                  if notepad.getCurrentFilename() == file_path:
                    num_success_paths += 1
                  else:
                    print("    - error: path is not opened.")
                else:
                  print("    - error: path does not exist.")
              else:
                append_cmdline_file_list.append(str(file_path_short_buf.value))
                num_success_paths += 1
            else:
              print("    - error: path is not opened: `ctypes.windll.kernel32.GetShortPathNameW` call is failed.")

              # fall back to long path
              if do_open_inplace:
                if os.path.isfile(file_path):
                  notepad.open(file_path)

                  if notepad.getCurrentFilename() == file_path:
                    num_success_paths += 1
                  else:
                    print("    - error: path is not opened.")
                else:
                  print("    - error: path does not exist.")
              else:
                # ISSUE:
                #   We have to skip append into a child command line, because in that case Notepad++ does not open the entire command line
                #   including not long file path arguments if at least one argument is a long file path!
                #
                #   OS:           Windows 8 x64
                #   Notepad++:    8.5.7 32-bit
                #   PythonScript: 1.5.4.0 32-bit
                #   Python:       2.7.18 32-bit
                #
                #append_cmdline_file_list.append(file_path)
                print("    - error: path is not opened.")

            #file_path_short_buf = None

          num_processed_paths += 1

    print()
    print('* Number of success paths: {} of {}'.format(str(num_success_paths), str(num_processed_paths)))
    print()

    if not do_open_inplace:
      if not do_append_by_child_instance:
        print('sending WM_COPYDATA messages to pid={}:'.format(enum_npp_windows.not_multiinst_pid_list[0]))
      else:
        print('executing child subprocess:')

      if len(append_cmdline_file_list):
        if not do_append_by_child_instance:
          if not hasattr(wintypes, 'LRESULT'):
            wintypes.LRESULT = ctypes.c_ssize_t

          user32 = ctypes.windll.user32

          user32.SendMessageW.restype = wintypes.LRESULT
          user32.SendMessageW.argtypes = [
            wintypes.HWND,    # [in] HWND   hWnd,
            wintypes.UINT,    # [in] UINT   Msg,
            wintypes.WPARAM,  # [in] WPARAM wParam,
            wintypes.LPARAM   # [in] LPARAM lParam
          ]

          WM_COPYDATA = 0x004A
          COPYDATA_FILENAMESW = 2

          if not hasattr(wintypes, 'ULONG_PTR'):
            if ctypes.sizeof(ctypes.c_void_p) == 8:
              wintypes.ULONG_PTR = ctypes.c_ulonglong
            else:
              wintypes.ULONG_PTR = ctypes.c_ulong

          class COPYDATASTRUCT(ctypes.Structure):
            _fields_ = [
              ('dwData', wintypes.ULONG_PTR),
              ('cbData', wintypes.DWORD),
              ('lpData', wintypes.LPVOID)
            ]

          copydata = COPYDATASTRUCT()
          copydata.dwData = COPYDATA_FILENAMESW
        else:
          global subprocess#, time
          import subprocess#, time

        # each command line must be not longer than a command line length limit
        cmdline_len_max = child_cmdline_len_limit

        # count accumulated command line length respective to white space characters
        white_space_chars = ' \t'

        if not do_append_by_child_instance:
          # virtual limitation for WM_COPYDATA
          child_subprocess_prefix_cmdline_list = []
        else:
          child_subprocess_prefix_cmdline_list = [sys.argv[0]] + child_cmdline_prefix_list[1:] + ['-nosession', '-noPlugin', '-z', '-launcher']

        def cmdline_len(arg_list):
          cmdline_len = 0
          arg_index = 0

          for arg in arg_list:
            if len(arg):
              if not do_append_by_child_instance:
                # always quoted
                cmdline_len += len(arg) + 2
              else:
                # conditionally quoted
                arg_has_white_space_char = any(elem in arg for elem in white_space_chars)
                cmdline_len += len(arg) + (2 if arg_has_white_space_char else 0)
            else: # empty argument
              cmdline_len += 2

            if arg_index:
              cmdline_len += 1 # space between arguments

            arg_index += 1

          return cmdline_len

        child_subprocess_prefix_cmdline_len = cmdline_len(child_subprocess_prefix_cmdline_list)

        while len(append_cmdline_file_list):
          file_path = append_cmdline_file_list.pop(0)
          file_path_list = [file_path]

          child_cmdline_file_path_list = file_path_list

          child_subprocess_prev_cmdline_len = child_subprocess_prefix_cmdline_len + (1 if child_subprocess_prefix_cmdline_len else 0) + cmdline_len(file_path_list)

          if len(append_cmdline_file_list):
            file_path = append_cmdline_file_list[0]
            file_path_list = [file_path]

            child_subprocess_next_cmdline_len = child_subprocess_prev_cmdline_len + (1 if child_subprocess_prev_cmdline_len else 0) + cmdline_len(file_path_list)

            while cmdline_len_max >= child_subprocess_next_cmdline_len:
              append_cmdline_file_list.pop(0)

              child_cmdline_file_path_list.append(file_path)

              child_subprocess_prev_cmdline_len = child_subprocess_next_cmdline_len

              if len(append_cmdline_file_list):
                file_path = append_cmdline_file_list[0]
                file_path_list = [file_path]

                child_subprocess_next_cmdline_len = child_subprocess_prev_cmdline_len + (1 if child_subprocess_prev_cmdline_len else 0) + cmdline_len(file_path_list)
              else:
                break

          if not do_append_by_child_instance and len(enum_npp_windows.not_multiinst_wnd_list):
            print('  - WM_COPYDATA: ' + str(child_subprocess_prefix_cmdline_list))
            print('    command line length: ' + str(child_subprocess_prev_cmdline_len))

            child_subprocess_prev_cmdline = ''
            file_index = 0

            for file_path in child_cmdline_file_path_list:
              print('    [{}] ({}) {}'.format(file_index, len(file_path), file_path))
              child_subprocess_prev_cmdline += (' ' if len(child_subprocess_prev_cmdline) else '') + '"' + file_path + '"'
              file_index += 1

            child_cmdline_buf = ctypes.create_unicode_buffer(child_subprocess_prev_cmdline) # must be quoted as in the command line

            copydata.cbData = ctypes.sizeof(child_cmdline_buf)
            copydata.lpData = ctypes.cast(child_cmdline_buf, wintypes.LPVOID)

            user32.SendMessageW(enum_npp_windows.not_multiinst_wnd_list[0], WM_COPYDATA,
              enum_npp_windows.notepadpp_hwnd if not enum_npp_windows.notepadpp_hwnd is None else 0, ctypes.addressof(copydata))
          else:
            print('  - ' + str(child_subprocess_prefix_cmdline_list))
            print('    command line length: ' + str(child_subprocess_prev_cmdline_len))

            file_index = 0

            for file_path in child_cmdline_file_path_list:
              print('    [{}] ({}) {}'.format(file_index, len(file_path), file_path))
              file_index += 1

            # ISSUE:
            #   Tests showed random application hang after the `subprocess.call`.
            #
            #   OS:           Windows 8 x64
            #   Notepad++:    8.5.7 32-bit
            #   PythonScript: 1.5.4.0 32-bit
            #   Python:       2.7.18 32-bit
            #
            #   Suggestion:
            #     Child Notepad++ process uses SendMessage to a random Notepad++ instance excluding itself,
            #     when the parent instance is blocked in the main thread by this function call to the parent process.
            #
            #   Workaround:
            #     The asynchronous subprocess call from here as `subprocess.popen` instead of `subprocess.call` is used
            #     to unblock the parent process to handle a child process call and the rest of messages.
            #
            # CAUTION:
            #   DO NOT USE this implementation because of this issue and other issues like wrong
            #   order of messages to process because of an asynchronous child call.
            #   Use direct notification to another instance which does not have has the `-multiInst` in the command line.
            #   This implementation is left as an alternative and the last method.
            #
            subprocess.Popen(child_subprocess_prefix_cmdline_list + child_cmdline_file_path_list, stdin = None, stdout = None, stderr = None, shell = False)

            #time.sleep(0.100) # pause to partially sync order of opening

        if not do_append_by_child_instance and len(enum_npp_windows.not_multiinst_wnd_list):
          if not no_activate_after_append:
            user32.SetForegroundWindow.restype = wintypes.BOOL
            user32.SetForegroundWindow.argtypes = [
              wintypes.HWND     # [in] HWND   hWnd
            ]

            user32.SetForegroundWindow(enum_npp_windows.not_multiinst_wnd_list[0])

      else:
        print('  - None')

      if not no_exit_after_append:
        sys.exit(0)

    if do_reopen_all_files:
      reopen_all_files(True, allow_reopen_unsaved_files, allow_reopen_edited_files)

  finally:
    if do_open_inplace and show_console_on_empty_open and not num_success_paths:
      console.show()

    if remove_file_list_after_open and open_from_file_list_path:
      os.remove(open_from_file_list_path)

    for dir_to_remove in dirs_to_remove_on_exit:
      notepad.callback(
        lambda args:
          shutil.rmtree(dir_to_remove)
        , [NOTIFICATION.SHUTDOWN])

def open_from_file_list(file_list):
  print('open_from_file_list:')

  global os
  import os

  num_opened = 0

  for file_path in file_list:
    print('  - ({}) {}'.format(len(file_path), file_path))
    if os.path.isfile(file_path):
      notepad.open(file_path)
      num_opened += 1
    else:
      print("    - error: path does not exist.")

  print()
  print('* Number of opened paths: ' + str(num_opened))
  print()

# closes (not minimizes) all windows
def close_all_npp_windows(not_multiinst = True, current_proc = True):
  global ctypes, wintypes
  import ctypes
  from ctypes import wintypes

  enum_npp_windows = EnumNppWindows()

  # enumerate Notepad++ instances as stand alone windows
  enum_notepadpp_windows(enum_npp_windows)

  user32 = ctypes.windll.user32

  if not hasattr(wintypes, 'LRESULT'):
    wintypes.LRESULT = ctypes.c_ssize_t

  user32.PostMessageW.restype = wintypes.LRESULT
  user32.PostMessageW.argtypes = [
    wintypes.HWND,    # [in] HWND   hWnd,
    wintypes.UINT,    # [in] UINT   Msg,
    wintypes.WPARAM,  # [in] WPARAM wParam,
    wintypes.LPARAM   # [in] LPARAM lParam
  ]

  WM_CLOSE = 0x0010

  # CAUTION:
  #   We close all windows, including all in a process.

  # multi instance windows at first
  for hwnd in enum_npp_windows.multiinst_wnd_list:
    user32.PostMessageW(hwnd, WM_CLOSE, 0, 0)

  # not multi instance (shared) windows at second
  if not_multiinst:
    for hwnd in enum_npp_windows.not_multiinst_wnd_list:
      user32.PostMessageW(hwnd, WM_CLOSE, 0, 0)

  # the current process at the last
  if current_proc:
    notepad.menuCommand(MENUCOMMAND.FILE_EXIT)

# `allow_not_selected` has meaning if `use_selection=True` and text is not selected
def get_current_tab_text(use_selection = False, allow_not_selected = True):
  text = None

  if not use_selection:
    text = editor.getText()
  else:
    text = editor.getSelText()

    if not text and allow_not_selected:
      text = editor.getText()

  return to_lf(text)

def get_prefix_path_regex_pattern(allow_env_var_prefix):
  if allow_env_var_prefix:
    # tested: https://regex101.com/r/BrmRSP
    return r'(["\'`])(?:(?![\\/=])\b[a-zA-Z]:[\\/]|\\\\\?\\[a-zA-Z]:[\\/]|%(?:(?!\1)[^\x00-\x1F\\/:?*<>|"\'`\r\n])+%[\\/]|\$\{(?:(?!\1)[^$%\x00-\x1F\\/:?*<>|"\r\n])+\}[\\/]|\$\((?:(?!\1)[^$%\x00-\x1F\\/:?*<>|"\r\n])+\)[\\/]|\$/\{(?:(?!\1)[^$%\x00-\x1F\\/:?*<>|"\r\n])+\}[\\/]|\$(?![{(\\/"\'`])(?:(?!\1)[^$%\x00-\x1F\\/:?*<>|"\r\n])+[\\/])(?:(?!\1)[^\x00-\x1F\\/:?*<>|"\r\n])+(?:[\\/](?:(?!\1)[^\x00-\x1F\\/:?*<>|"\r\n])+)*[\\/]?(?!:[\\/])\1|(["\'`]?)(?:(?![\\/=])\b[a-zA-Z]:[\\/]|\\\\\?\\[a-zA-Z]:[\\/]|%(?:(?!\1)[^\x00-\x1F\\/:?*<>|"\'`\r\n])+%[\\/]|\$\{(?:(?!\1)[^$%\x00-\x1F\\/:?*<>|"\r\n])+\}[\\/]|\$\((?:(?!\1)[^$%\x00-\x1F\\/:?*<>|"\r\n])+\)[\\/]|\$/\{(?:(?!\1)[^$%\x00-\x1F\\/:?*<>|"\r\n])+\}[\\/]|\$(?![{(\\/"\'`])(?:(?!\1)[^$%\x00-\x1F\\/:?*<>|"\'`\r\n])+[\\/])(?:(?!\1)[^\x00-\x1F\\/:?*<>|"\'`\r\n])+(?:[\\/](?:(?!\1)[^\x00-\x1F\\/:?*<>|"\'`\r\n])+)*[\\/]?(?!:[\\/])\2'

  # tested: https://regex101.com/r/tmH0TV
  return r'(["\'`])(?:(?![\\/=])\b[a-zA-Z]:[\\/]|\\\\\?\\[a-zA-Z]:[\\/])(?:(?!\1)[^\x00-\x1F\\/:?*<>|"\r\n])+(?:[\\/](?:(?!\1)[^\x00-\x1F\\/:?*<>|"\r\n])+)*[\\/]?(?!:[\\/])\1|(["\'`]?)(?:(?![\\/=])\b[a-zA-Z]:[\\/]|\\\\\?\\[a-zA-Z]:[\\/])(?:(?!\1)[^\x00-\x1F\\/:?*<>|"\'`\r\n])+(?:[\\/](?:(?!\1)[^\x00-\x1F\\/:?*<>|"\'`\r\n])+)*[\\/]?(?!:[\\/])\2'

def get_bat_prefix_path_regex_pattern(allow_builtins):
  # tested: https://regex101.com/r/YKcTef

  if allow_builtins:
    return r'(["\'`])(?:%+[\w.@#$]+%+[/\\](?:(?!\1)[^"|\r\n])+|%+\??~?[fdpnxs]*0(?:(?!\1)[^"|\r\n])*?[/\\](?:(?!\1)[^"|\r\n])+)\1'

  return r'(["\'`])%+[\w.@#$]+%+[/\\](?:(?!\1)[^"|\r\n])+\1'

def search_prefix_paths_in_current_tab(use_selection = False, allow_not_selected = True, allow_env_var_prefix = True):
  text = get_current_tab_text(use_selection, allow_not_selected)

  if not text:
    return None

  # case sensitive because there is no need to use insensitive search (slower)
  return [m.group(0) for m in re.finditer(get_prefix_path_regex_pattern(allow_env_var_prefix), text, re.MULTILINE)]

def search_bat_prefix_paths_in_current_tab(use_selection = False, allow_not_selected = True, allow_builtins = True):
  text = get_current_tab_text(use_selection, allow_not_selected)

  if not text:
    return None

  # case sensitive because there is no need to use insensitive search (slower)
  return [m.group(0) for m in re.finditer(get_bat_prefix_path_regex_pattern(allow_builtins), text, re.MULTILINE)]

# trim_placeholder_on_expand: trim `%..%VAR%..%` to `%VAR%` on expansion
# skip_var_expand: skip a variable expansion, except placeholder trim (a variable existence check is skipped too)
# return: expanded_str, is_expanded
def expand_path_line(path, trim_placeholder_on_expand, skip_var_expand = False):
  if not len(path) > 0:
    return path

  global os, re
  import os, re

  is_expanded = False
  lstr = ''
  vstr = ''
  rstr = path

  trim_rstr = False

  # %VAR%|${VAR}|$(VAR)|$/{VAR}|$VAR
  match_str = r'([^\r\n]*?)(%([^%\\/]+)%|\$\{([^$%\\/]+)\}|\$\(([^$%\\/]+)\)|\$/\{([^$%\\/]+)\}|\$([^$%\\/]+))(.*)'
  vstr_index_begin = 3
  vstr_index_end = 8

  while len(rstr) > 0:
    path_match = re.match(match_str, rstr, re.DOTALL)

    if not path_match:
      break

    vstr = ''

    for vstr_index in range(vstr_index_begin, vstr_index_end):
      vstr = path_match.group(vstr_index)
      if not vstr is None and len(vstr) > 0:
        break

    if vstr is None or not len(vstr) > 0:
      break

    if not skip_var_expand:
      if vstr not in os.environ:
        # don't expand not existed variables
        if not trim_rstr:
          lstr += path_match.group(1) + path_match.group(2)
        else:
          lstr += path_match.group(1).lstrip('%') + path_match.group(2)
        rstr = path_match.group(vstr_index_end)
        trim_rstr = False
        continue

      val = os.environ.get(vstr)

      if not len(val) > 0:
        # don't expand existed empty variables
        if not trim_rstr:
          lstr += path_match.group(1) + path_match.group(2)
        else:
          lstr += path_match.group(1).lstrip('%') + path_match.group(2)
        rstr = path_match.group(vstr_index_end)
        trim_rstr = False
        continue
    else:
      # don't expand a matched variable
      val = path_match.group(2)

    if not trim_placeholder_on_expand or vstr_index != vstr_index_begin:
      if not trim_rstr:
        lstr += path_match.group(1) + val
      else:
        lstr += path_match.group(1).lstrip('%') + val
        trim_rstr = False
    else:
      prev_prefix_str = path_match.group(1)

      if not trim_rstr:
        prefix_str = prev_prefix_str.rstrip('%')
        trim_rstr = True
      else:
        prefix_str = prev_prefix_str.strip('%')

      lstr += prefix_str + val

      if skip_var_expand and prefix_str != prev_prefix_str:
        is_expanded = True # a trim is still a path line expansion

    if not skip_var_expand:
      is_expanded = True

    rstr = path_match.group(vstr_index_end)

  if len(rstr) > 0:
    if not trim_rstr:
      lstr += rstr
    else:
      lstr += rstr.lstrip('%')

  return lstr, is_expanded

def copy_prefix_paths_from_tab_to_new_tab(
    insert_tab_file_path_as_header_comment = True,
    use_selection = False, allow_not_selected = True,
    allow_env_var_prefix = True, allow_expand_env_vars = True, add_file_url_prefix = True):
  print('copy_prefix_paths_from_tab_to_new_tab:')

  global re
  import re

  path_list = search_prefix_paths_in_current_tab(use_selection, allow_not_selected, allow_env_var_prefix)

  if not path_list:
    return None

  active_file = notepad.getCurrentFilename()

  # copy current tab encoding and EOL format
  tab_encoding = notepad.getEncoding()
  tab_eol = notepad.getFormatType()

  notepad.new()

  notepad.setEncoding(tab_encoding)
  notepad.setFormatType(tab_eol)

  if insert_tab_file_path_as_header_comment:
    editor.appendText('# ' + active_file + '\n\n')

  for path in path_list:
    path = path.strip(' "\'`')

    if path:
      if allow_expand_env_vars:
        path, _ = expand_path_line(path, True)

      if path and add_file_url_prefix:
        path = r'file://' + path

      if path:
        editor.appendText(path + '\n')

def copy_prefix_paths_from_tabs_to_new_tab(
    insert_tab_file_path_as_header_comment = True, allow_header_for_empty_path_list = False,
    use_selection = False, allow_not_selected = True,
    allow_env_var_prefix = True, allow_expand_env_vars = True,
    add_file_url_prefix = True, reactive_current_at_last = False):
  print('copy_prefix_paths_from_tabs_to_new_tab:')

  global os, re
  import os, re

  all_files = notepad.getFiles() # list of tuples
  active_file = notepad.getCurrentFilename()

  text = ''
  num_tab_file_paths = 0

  tab_encoding = None
  tab_eol = None
  has_tabs_different_encoding = False
  has_tabs_different_eol = False

  for f in all_files:
    file_path = f[0]
    path_list = []

    notepad.activateFile(file_path)

    # copy current tab encoding and EOL format in case if is the same for all file (saved) tabs
    text_encoding = notepad.getEncoding()
    text_eol = notepad.getFormatType()

    if os.path.isfile(file_path): # if a tab is a file opened or a new tab which is saved to a file
      path_list = search_prefix_paths_in_current_tab(use_selection, allow_not_selected, allow_env_var_prefix)

      if not has_tabs_different_encoding:
        if not tab_encoding is None:
          if tab_encoding != text_encoding:
            has_tabs_different_encoding = True
        else:
          tab_encoding = text_encoding

      if not has_tabs_different_eol:
        if not text_eol is None:
          if tab_eol != text_eol:
            has_tabs_different_eol = True
        else:
          tab_eol = text_eol

    if num_tab_file_paths:
      text += '\n'

    num_tab_file_paths = 0

    if insert_tab_file_path_as_header_comment and (allow_header_for_empty_path_list or len(path_list)):
      text += '# ' + file_path + '\n\n'

    for path in path_list:
      path = path.strip(' "\'`')

      if path:
        num_tab_file_paths += 1

        if allow_expand_env_vars:
          path, _ = expand_path_line(path, True)

        if path and add_file_url_prefix:
          path = r'file://' + path

        if path:
          text += path + '\n'

  notepad.new()

  # use default encoding and EOL format in case of different encoding/EOL in tabs
  if has_tabs_different_encoding or tab_encoding is None:
    tab_encoding = BUFFERENCODING.COOKIE # utf-8

  if has_tabs_different_eol or tab_eol is None:
    tab_eol = FORMATTYPE.WIN # \r\n

  notepad.setEncoding(tab_encoding)
  notepad.setFormatType(tab_eol)

  editor.appendText(text)

  if reactive_current_at_last:
    notepad.activateFile(active_file)

# bat prefix is limited to %-variables ($-variables does not check)
def copy_bat_prefix_paths_from_tabs_to_new_instance_tabs(
    insert_tab_file_path_as_header_comment = True, allow_header_for_empty_path_list = False,
    use_selection = False, allow_not_selected = True,
    allow_builtins = True, allow_expand_prefix = False,
    add_file_url_prefix = True):
  print('copy_bat_prefix_paths_from_tabs_to_new_instance_tabs:')

  global os, re, sys, tempfile, subprocess, Path
  import os, re, sys, tempfile, subprocess
  from pathlib import Path

  all_files = notepad.getFiles() # list of tuples
  active_file = notepad.getCurrentFilename()

  file_index = -1
  num_tab_file_paths = 0

  with tempfile.TemporaryDirectory(
    prefix = os.path.splitext(os.path.basename(SOURCE_FILE))[0] + '-' if 'SOURCE_FILE' in globals() else 'tmp-',
    delete = False) as tmp_dir:

    tmp_file_list_path = Path(tmp_dir) / 'file_list.txt'

    with tmp_file_list_path.open(mode = 'w+t', newline = '\r\n', encoding = 'utf-8') as tmp_file_list:
      for f in all_files:
        file_index += 1
        file_path = f[0]

        notepad.activateFile(file_path)

        # copy current tab encoding and EOL format
        text_encoding = notepad.getEncoding()

        match editor.getEOLMode(): # get current tab line return mode
          case 1:
            text_lr = '\r'
          case 2:
            text_lr = '\n'
          case _:
            text_lr = '\r\n' # default

        path_list = []

        if os.path.isfile(file_path): # if a tab is a file opened or a new tab which is saved to a file
          path_list = search_bat_prefix_paths_in_current_tab(use_selection, allow_not_selected, allow_builtins)

        text = ''

        if insert_tab_file_path_as_header_comment and (allow_header_for_empty_path_list or len(path_list)):
          text += '# ' + file_path + '\n\n'

        for path in path_list:
          path = path.strip(' "\'`')

          if path:
            if allow_expand_prefix:
              path, _ = expand_path_line(path, True)

            if path and add_file_url_prefix:
              path = r'file://' + path

            if path:
              text += path + '\n'

        if text:
          num_tab_file_paths += 1

          tmp_file_dir = Path(tmp_dir) / f"{file_index:04d}"

          tmp_file_dir.mkdir(parents = True, exist_ok = True)

          tab_file_path = tmp_file_dir / Path(file_path).name

          tmp_file_list.write(str(tab_file_path) + '\n')

          # NOTE: we open only in the `binary` mode to write both BOM bytes and text
          with tab_file_path.open('w+b') as tab_file:
            if has_encoding_bom(text_encoding):
              tab_file.write(get_bom_bytes(text_encoding))

            tab_file.write(text.replace('\n', text_lr).encode(get_encoding_str(text_encoding, 'utf-8')))

      if num_tab_file_paths:
        try:
          subprocess.Popen(
            [
              sys.argv[0], '-nosession', '-multiInst',
              '-z', '--from_utf8',
              '-z', '--open_from_file_list', '-z', str(tmp_file_list_path).replace('\\','\\\\'),
              '-z', '--remove_dir_on_exit', '-z', str(tmp_dir).replace('\\','\\\\'),
              '-z', '--show_console_on_empty_open'
            ],
            stdin = None, stdout = None, stderr = None, shell = False)

        except:
          shutil.rmtree(tmp_dir)

    # CAUTION: `tmp_dir` remove is blocked by opened inner `tmp_file_list`
    if not num_tab_file_paths:
      shutil.rmtree(tmp_dir)

  notepad.activateFile(active_file)

def open_prefix_paths_from_tab_as_new_instance_tabs(
    use_selection = False, allow_not_selected = True,
    allow_env_var_prefix = True, allow_expand_env_vars = False):
  print('open_prefix_paths_from_tab_as_new_instance_tabs:')

  global re
  import re

  path_list = search_prefix_paths_in_current_tab(use_selection, allow_not_selected, allow_env_var_prefix)

  if not path_list:
    return None

  global os, sys, tempfile, subprocess
  import os, sys, tempfile, subprocess

  with tempfile.NamedTemporaryFile(
    prefix = os.path.splitext(os.path.basename(SOURCE_FILE))[0] + '-' if 'SOURCE_FILE' in globals() else 'tmp-',
    mode = 'w+t', newline = '\r\n', encoding = 'utf-8', delete = False) as tmp_file:

    for path in path_list:
      path = path.strip(' "\'`')

      if path and allow_expand_env_vars:
        path, _ = expand_path_line(path, True)

      if path:
        tmp_file.write(path + "\n")

    subprocess.Popen(
      [
        sys.argv[0], '-nosession', '-multiInst',
        '-z', '--from_utf8', '-z', '--remove_file_list_after_open',
        '-z', '--open_from_file_list', '-z', tmp_file.name.replace('\\','\\\\'),
        '-z', '--show_console_on_empty_open'
      ],
      stdin = None, stdout = None, stderr = None, shell = False)

  notepad.activateFile(active_file)

def expand_env_vars_from_tab_to_new_tab(
    use_selection = False, allow_not_selected = True,
    close_new_tab_if_not_expanded = False):
  print('expand_env_vars_from_tab_to_new_tab:')

  global io
  import io

  tab_text = get_current_tab_text(use_selection, allow_not_selected)

  if not tab_text:
    return

  active_file = notepad.getCurrentFilename()

  # copy current tab encoding and EOL format
  tab_encoding = notepad.getEncoding()
  tab_eol = notepad.getFormatType()

  notepad.new()

  notepad.setEncoding(tab_encoding)
  notepad.setFormatType(tab_eol)

  # To iterate over lines instead chars.
  # (see details: https://stackoverflow.com/questions/3054604/iterate-over-the-lines-of-a-string/3054898#3054898)
  file_lines = io.StringIO(tab_text)

  has_expansion = False

  for line in file_lines:
    line, is_line_expanded = expand_path_line(line, True)
    has_expansion |= is_line_expanded
    editor.appendText(line)

  if close_new_tab_if_not_expanded and not has_expansion:
    editor.setSavePoint()
    notepad.close()

def expand_env_vars_from_tabs_to_new_instance_tabs(
    use_selection = False, allow_not_selected = True,
    skip_new_tab_if_not_expanded = False):
  print('expand_env_vars_from_tabs_to_new_instance_tabs:')

  global os, sys, io, re, shutil, tempfile, subprocess, Path
  import os, sys, io, re, shutil, tempfile, subprocess
  from pathlib import Path

  all_files = notepad.getFiles() # list of tuples
  active_file = notepad.getCurrentFilename()

  file_index = -1
  num_tab_file_paths = 0

  with tempfile.TemporaryDirectory(
    prefix = os.path.splitext(os.path.basename(SOURCE_FILE))[0] + '-' if 'SOURCE_FILE' in globals() else 'tmp-',
    delete = False) as tmp_dir:

    tmp_file_list_path = Path(tmp_dir) / 'file_list.txt'

    with tmp_file_list_path.open(mode = 'w+t', newline = '\r\n', encoding = 'utf-8') as tmp_file_list:
      for f in all_files:
        file_index += 1
        file_path = f[0]

        notepad.activateFile(file_path)

        # copy current tab encoding and EOL format
        text_encoding = notepad.getEncoding()

        match editor.getEOLMode(): # get current tab line return mode
          case 1:
            text_lr = '\r'
          case 2:
            text_lr = '\n'
          case _:
            text_lr = '\r\n' # default

        tab_text = ''

        if os.path.isfile(file_path): # if a tab is a file opened or a new tab which is saved to a file
          tab_text = get_current_tab_text(use_selection, allow_not_selected)

        has_expansion = False
        text = ''

        if tab_text:
          # To iterate over lines instead chars.
          # (see details: https://stackoverflow.com/questions/3054604/iterate-over-the-lines-of-a-string/3054898#3054898)
          file_lines = io.StringIO(tab_text)

          for line in file_lines:
            line, is_line_expanded = expand_path_line(line, True)
            has_expansion |= is_line_expanded
            text += line

        if text and (not skip_new_tab_if_not_expanded or has_expansion):
          num_tab_file_paths += 1

          tmp_file_dir = Path(tmp_dir) / f"{file_index:04d}"

          tmp_file_dir.mkdir(parents = True, exist_ok = True)

          tab_file_path = tmp_file_dir / Path(file_path).name

          tmp_file_list.write(str(tab_file_path) + '\n')

          # NOTE: we open only in the `binary` mode to write both BOM bytes and text
          with tab_file_path.open('w+b') as tab_file:
            if has_encoding_bom(text_encoding):
              tab_file.write(get_bom_bytes(text_encoding))

            tab_file.write(text.replace('\n', text_lr).encode(get_encoding_str(text_encoding, 'utf-8')))

      if num_tab_file_paths:
        try:
          subprocess.Popen(
            [
              sys.argv[0], '-nosession', '-multiInst',
              '-z', '--from_utf8',
              '-z', '--open_from_file_list', '-z', str(tmp_file_list_path).replace('\\','\\\\'),
              '-z', '--remove_dir_on_exit', '-z', str(tmp_dir).replace('\\','\\\\'),
              '-z', '--show_console_on_empty_open'
            ],
            stdin = None, stdout = None, stderr = None, shell = False)

        except:
          shutil.rmtree(tmp_dir)

    # CAUTION: `tmp_dir` remove is blocked by opened inner `tmp_file_list`
    if not num_tab_file_paths:
      shutil.rmtree(tmp_dir)

  notepad.activateFile(active_file)

def merge_prefix_paths_from_tab_to_new_tab(
    use_selection = False, allow_not_selected = True):
  print('merge_prefix_paths_from_tab_to_new_tab:')

  import_internals('CaseInsensitiveSet')

  global io
  import io

  tab_text = get_current_tab_text(use_selection, allow_not_selected)

  if not tab_text:
    return

  active_file = notepad.getCurrentFilename()

  # copy current tab encoding and EOL format
  tab_encoding = notepad.getEncoding()
  tab_eol = notepad.getFormatType()

  notepad.new()

  notepad.setEncoding(tab_encoding)
  notepad.setFormatType(tab_eol)

  # To iterate over lines instead chars.
  # (see details: https://stackoverflow.com/questions/3054604/iterate-over-the-lines-of-a-string/3054898#3054898)
  file_lines = io.StringIO(tab_text)

  merged_file_lines = CaseInsensitiveSet() # merged, but not sorted

  for line in file_lines:
    line, _ = expand_path_line(line, True, True)
    merged_file_lines.add(line)

  # sort, comments to beginning
  merged_file_lines = sorted(merged_file_lines, key = lambda line: not line.lstrip().startswith("#"))

  prev_is_header = True
  has_header = False

  for line in sorted(merged_file_lines):
    next_is_header = line.lstrip().startswith("#")

    if not has_header and next_is_header:
      has_header = True

    if not next_is_header and prev_is_header and has_header:
      editor.appendText('\n')

    if line and line != '\n':
      editor.appendText(line)

    prev_is_header = next_is_header

def merge_prefix_paths_from_tabs_to_new_instance_tabs(
    use_selection = False, allow_not_selected = True):
  print('merge_prefix_paths_from_tabs_to_new_instance_tabs:')

  import_internals('CaseInsensitiveSet')

  global os, sys, io, re, shutil, tempfile, subprocess, Path
  import os, sys, io, re, shutil, tempfile, subprocess
  from pathlib import Path

  all_files = notepad.getFiles() # list of tuples
  active_file = notepad.getCurrentFilename()

  file_index = -1
  num_tab_file_paths = 0

  with tempfile.TemporaryDirectory(
    prefix = os.path.splitext(os.path.basename(SOURCE_FILE))[0] + '-' if 'SOURCE_FILE' in globals() else 'tmp-',
    delete = False) as tmp_dir:

    tmp_file_list_path = Path(tmp_dir) / 'file_list.txt'

    with tmp_file_list_path.open(mode = 'w+t', newline = '\r\n', encoding = 'utf-8') as tmp_file_list:
      for f in all_files:
        file_index += 1
        file_path = f[0]

        notepad.activateFile(file_path)

        # copy current tab encoding and EOL format
        text_encoding = notepad.getEncoding()

        match editor.getEOLMode(): # get current tab line return mode
          case 1:
            text_lr = '\r'
          case 2:
            text_lr = '\n'
          case _:
            text_lr = '\r\n' # default

        tab_text = ''

        if os.path.isfile(file_path): # if a tab is a file opened or a new tab which is saved to a file
          tab_text = get_current_tab_text(use_selection, allow_not_selected)

        has_expansion = False
        text = ''

        if tab_text:
          # To iterate over lines instead chars.
          # (see details: https://stackoverflow.com/questions/3054604/iterate-over-the-lines-of-a-string/3054898#3054898)
          file_lines = io.StringIO(tab_text)

          merged_file_lines = CaseInsensitiveSet() # merged, but not sorted

          for line in file_lines:
            line, _ = expand_path_line(line, True, True)
            merged_file_lines.add(line)

          # sort, comments to beginning
          merged_file_lines = sorted(merged_file_lines, key = lambda line: not line.lstrip().startswith("#"))

          prev_is_header = True
          has_header = False

          for line in sorted(merged_file_lines):
            next_is_header = line.lstrip().startswith("#")

            if not has_header and next_is_header:
              has_header = True

            if not next_is_header and prev_is_header and has_header:
              text += '\n'

            if line and line != '\n':
              text += line

            prev_is_header = next_is_header

        if text:
          num_tab_file_paths += 1

          tmp_file_dir = Path(tmp_dir) / f"{file_index:04d}"

          tmp_file_dir.mkdir(parents = True, exist_ok = True)

          tab_file_path = tmp_file_dir / Path(file_path).name

          tmp_file_list.write(str(tab_file_path) + '\n')

          # NOTE: we open only in the `binary` mode to write both BOM bytes and text
          with tab_file_path.open('w+b') as tab_file:
            if has_encoding_bom(text_encoding):
              tab_file.write(get_bom_bytes(text_encoding))

            tab_file.write(text.replace('\n', text_lr).encode(get_encoding_str(text_encoding, 'utf-8')))

      if num_tab_file_paths:
        try:
          subprocess.Popen(
            [
              sys.argv[0], '-nosession', '-multiInst',
              '-z', '--from_utf8',
              '-z', '--open_from_file_list', '-z', str(tmp_file_list_path).replace('\\','\\\\'),
              '-z', '--remove_dir_on_exit', '-z', str(tmp_dir).replace('\\','\\\\'),
              '-z', '--show_console_on_empty_open'
            ],
            stdin = None, stdout = None, stderr = None, shell = False)

        except:
          shutil.rmtree(tmp_dir)

    # CAUTION: `tmp_dir` remove is blocked by opened inner `tmp_file_list`
    if not num_tab_file_paths:
      shutil.rmtree(tmp_dir)

  notepad.activateFile(active_file)
