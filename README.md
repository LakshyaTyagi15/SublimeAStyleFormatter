# SublimeAStyleFormatter

A code formatter plugin for Sublime Text powered by Artistic Style (AStyle).

## About This Fork

This repository is a modified version of [SublimeAStyleFormatter](https://github.com/timonwong/SublimeAStyleFormatter), originally developed by Timon Wong.

The original project has not been actively maintained for a long time, which resulted in compatibility issues with newer Python versions.

This fork was created to address these compatibility issues and continue using the extension with newer versions of Sublime Text.

- **Original Author:** [Timon Wong](https://github.com/timonwong)
- **Compatibility Fixes:** [Lakshya Tyagi](https://github.com/LakshyaTyagi15)
- **Original Repository:** https://github.com/timonwong/SublimeAStyleFormatter
- **License:** MIT License

## Description

SublimeAStyleFormatter is a simple code formatter plugin for Sublime Text.

It provides the ability to format:

- C
- C++
- CUDA C++
- OpenCL
- Arduino
- C#
- Java

**Note:** Syntax files must be installed separately for CUDA C++ and OpenCL.

## Installation

### With Git (Recommended)

Open Sublime Text and navigate to:

**Preferences > Browse Packages**

Open a terminal in the Packages directory and execute:

```bash
git clone https://github.com/LakshyaTyagi15/SublimeAStyleFormatter.git
```

Restart Sublime Text after installation.

If you already have the original extension installed, back up your settings and remove the original package before installing this version.

### Without Git

1. Download the source code from this repository.
2. Extract the downloaded ZIP file.
3. Rename the extracted folder to `SublimeAStyleFormatter`.
4. Move the folder to the Sublime Text Packages directory.
5. Restart Sublime Text.

### Packages Directory

#### Sublime Text 4

- **Windows:** `%APPDATA%\Sublime Text\Packages\`
- **Linux:** `~/.config/sublime-text/Packages/`
- **macOS:** `~/Library/Application Support/Sublime Text/Packages/`

#### Sublime Text 3

- **Windows:** `%APPDATA%\Sublime Text 3\Packages\`
- **Linux:** `~/.config/sublime-text-3/Packages/`
- **macOS:** `~/Library/Application Support/Sublime Text 3/Packages/`

#### Sublime Text 2

- **Windows:** `%APPDATA%\Sublime Text 2\Packages\`
- **Linux:** `~/.config/sublime-text-2/Packages/`
- **macOS:** `~/Library/Application Support/Sublime Text 2/Packages/`

The actual Packages directory can always be accessed through **Preferences > Browse Packages**.

### Updating This Fork

If you installed this extension using Git, navigate to the extension directory and execute:

```bash
git pull
```

Restart Sublime Text if necessary.

### Package Control

The original version of SublimeAStyleFormatter is available through [Package Control](https://packagecontrol.io/).

However, to use the compatibility fixes provided by this fork, follow the manual installation instructions above.

## Usage

### Key Bindings

The default key bindings of the original plugin are:

**Windows and Linux:**

- `Ctrl + Alt + F` — Format current file.
- `Ctrl + K`, `Ctrl + F` — Format current selection.

**macOS:**

- `Ctrl + Alt + F` — Format current file.
- `Cmd + K`, `Cmd + F` — Format current selection.

### Command Palette

Open the Command Palette using:

- **Windows and Linux:** `Ctrl + Shift + P`
- **macOS:** `Cmd + Shift + P`

Search for the following commands:

- `SublimeAStyleFormatter: Format Current File`
- `SublimeAStyleFormatter: Format Current Selection`

## Settings

### Per-project Settings

Before starting, you may want to have a look at the `SublimeAStyleFormatter.sublime-settings` file.

To edit your project settings, select **Project > Edit Project** from the main menu.

A project configuration containing per-project settings for SublimeAStyleFormatter should look like this:

```json
{
    "settings": {
        "AStyleFormatter": {
        }
    }
}
```

For example, if you do not want to inherit the default settings and instead want to use separate AStyle configuration files for C and C++, your project configuration might look like this:

```json
{
    "settings": {
        "AStyleFormatter": {
            "options_default": {
                "indent": "spaces",
                "indent-spaces": 2
            },
            "options_c": {
                "use_only_additional_options": true,
                "additional_options_file": "/path/to/your/astylerc/for/c"
            },
            "options_c++": {
                "use_only_additional_options": true,
                "additional_options_file": "/path/to/your/astylerc/for/c++"
            }
        }
    }
}
```

## Changes in This Fork

- Fixed compatibility issues related to Python version upgrades.
- Updated installation instructions for this fork.

## Original Changelog

Refer to [CHANGELOG.md](./CHANGELOG.md) for the original project's version history.

## Credits

### Original Developer

**[Timon Wong](https://github.com/timonwong)**

Original creator and developer of SublimeAStyleFormatter.

All credit for the original implementation goes to Timon Wong and the original contributors.

### Compatibility Fixes

**[Lakshya Tyagi](https://github.com/LakshyaTyagi15)**

Contributed compatibility fixes for newer Python versions.

### Artistic Style

[Artistic Style](https://sourceforge.net/projects/astyle/) is a free and lightweight automatic source code formatter for C, C++, C#, and Java.

It is licensed under the [GNU Lesser General Public License version 3.0](http://astyle.sourceforge.net/license.html).

## License

This plugin is licensed under the MIT License.

Copyright (c) 2012-2015 Timon Wong

    Permission is hereby granted, free of charge, to any person obtaining a copy of
    this software and associated documentation files (the "Software"), to deal in
    the Software without restriction, including without limitation the rights to
    use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
    of the Software, and to permit persons to whom the Software is furnished to do
    so, subject to the following conditions:

    The above copyright notice and this permission notice shall be included in all
    copies or substantial portions of the Software.

    THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
    IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
    FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
    AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
    LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
    OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
    SOFTWARE.

See [LICENSE](./LICENSE) for more details.

## Support the Original Author

If you find the original project useful, consider supporting its original developer, Timon Wong.

[Donate via PayPal](https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&hosted_button_id=GGVE2BPUP7KEC)

## Donors

See [DONORS.md](./DONORS.md) for the list of donors who supported the original project.