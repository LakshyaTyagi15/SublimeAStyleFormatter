"""
pyastyle subprocess wrapper.

Replaces the original C extension (which required a specific Python ABI) with
a subprocess call to the system `astyle` command-line binary.  This makes the
package immune to Python version changes in Sublime Text's plugin host.

Provides the same public API consumed by AStyleFormat.py:
    pyastyle.format(code, options)   -> formatted code string
    pyastyle.version()               -> version string, e.g. "3.6.18"
    pyastyle.error                   -> exception class raised on failures
"""

import subprocess
import shlex
import os
import re

# ---------------------------------------------------------------------------
# Locate the astyle binary once at import time
# ---------------------------------------------------------------------------
_ASTYLE_BINARY = None


def _find_astyle():
    """Return the absolute path to `astyle`, or None if not found."""
    global _ASTYLE_BINARY
    if _ASTYLE_BINARY is not None:
        return _ASTYLE_BINARY

    # Check common locations + PATH
    search_paths = [
        # Arch / most Linux distros
        '/usr/bin/astyle',
        '/usr/local/bin/astyle',
        # Homebrew (macOS)
        '/opt/homebrew/bin/astyle',
    ]
    for p in search_paths:
        if os.path.isfile(p) and os.access(p, os.X_OK):
            _ASTYLE_BINARY = p
            return _ASTYLE_BINARY

    # Fallback: rely on PATH
    try:
        result = subprocess.run(
            ['which', 'astyle'],
            capture_output=True, text=True, timeout=5,
        )
        if result.returncode == 0 and result.stdout.strip():
            _ASTYLE_BINARY = result.stdout.strip()
            return _ASTYLE_BINARY
    except Exception:
        pass

    return None


# ---------------------------------------------------------------------------
# Exception class — matches the attribute name used in AStyleFormat.py
# (``except pyastyle.error``)
# ---------------------------------------------------------------------------
class error(Exception):
    """Raised when astyle formatting fails."""
    pass


# ---------------------------------------------------------------------------
# Core API
# ---------------------------------------------------------------------------
_version_cache = None


def version():
    """Return the astyle version string, e.g. '3.6.18'."""
    global _version_cache
    if _version_cache is not None:
        return _version_cache

    binary = _find_astyle()
    if binary is None:
        return 'unknown'

    try:
        result = subprocess.run(
            [binary, '--version'],
            capture_output=True, text=True, timeout=10,
        )
        # Output is on stdout or stderr depending on version, e.g.:
        #   "Artistic Style Version 3.6.18"
        combined = (result.stdout + result.stderr).strip()
        m = re.search(r'(\d+\.\d+(?:\.\d+)?)', combined)
        if m:
            _version_cache = m.group(1)
        else:
            _version_cache = combined or 'unknown'
    except Exception:
        _version_cache = 'unknown'

    return _version_cache


# ---------------------------------------------------------------------------
# Option compatibility: astyle 3.x renamed many options.
# The plugin's Options.py generates the OLD names (matching astyle 2.x /
# the old pyastyle C library).  We translate them here so the CLI accepts them.
# ---------------------------------------------------------------------------
_OPTION_RENAME_MAP = {
    # astyle 3.x: "brackets" → "braces"
    'break-closing-brackets':   'break-closing-braces',
    'add-brackets':             'add-braces',
    'add-one-line-brackets':    'add-one-line-braces',
    'remove-brackets':          'remove-braces',
    'keep-one-line-blocks':     'keep-one-line-blocks',      # unchanged, kept for clarity
    # astyle 3.1+: renamed indent option
    'max-instatement-indent':   'max-continuation-indent',
}


def _translate_option(opt):
    """Translate a single CLI option from old astyle 2.x name to 3.x name."""
    # Options look like:  --name   or  --name=value
    if not opt.startswith('--'):
        return opt
    bare = opt[2:]  # strip leading --
    # Split on first '=' to separate name from value
    if '=' in bare:
        name, sep, value = bare.partition('=')
    else:
        name, sep, value = bare, '', ''
    new_name = _OPTION_RENAME_MAP.get(name)
    if new_name is not None:
        return '--' + new_name + sep + value
    return opt


def format(code, options=''):
    """
    Format *code* using the system ``astyle`` binary.

    Parameters
    ----------
    code : str
        The source code to format.
    options : str
        A whitespace-separated string of astyle CLI options,
        e.g. ``"--mode=c --style=linux --indent=spaces=4"``.

    Returns
    -------
    str
        The formatted source code.

    Raises
    ------
    pyastyle.error
        If the astyle binary is missing or returns an error.
    """
    binary = _find_astyle()
    if binary is None:
        # Lazy import — sublime may not be available at top-level during tests.
        try:
            import sublime
            sublime.error_message(
                'SublimeAStyleFormatter Error\n\n'
                'The "astyle" command-line tool was not found on your system.\n\n'
                'Please install it:\n'
                '  Arch Linux:  sudo pacman -S astyle\n'
                '  Debian/Ubuntu:  sudo apt install astyle\n'
                '  macOS (Homebrew):  brew install astyle\n'
                '  Windows (Chocolatey):  choco install astyle\n\n'
                'Then restart Sublime Text.'
            )
        except Exception:
            pass
        raise error(
            'astyle binary not found. '
            'Install it (e.g. "sudo pacman -S astyle") and restart Sublime Text.'
        )

    # Build the command: astyle [options]
    # Translate deprecated option names for astyle 3.x compatibility.
    cmd = [binary]
    if options:
        cmd.extend(_translate_option(o) for o in shlex.split(options))

    try:
        result = subprocess.run(
            cmd,
            input=code,
            capture_output=True,
            text=True,
            timeout=30,
        )
    except FileNotFoundError:
        raise error('astyle binary not found at: %s' % binary)
    except subprocess.TimeoutExpired:
        raise error('astyle timed out after 30 seconds')
    except Exception as e:
        raise error('Failed to run astyle: %s' % e)

    if result.returncode != 0:
        stderr = result.stderr.strip()
        raise error('astyle returned exit code %d: %s' % (result.returncode, stderr))

    return result.stdout

