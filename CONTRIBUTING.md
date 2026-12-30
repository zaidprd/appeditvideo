# Contributing to AppEditVideo

AppEditVideo is an adaptation of claude-youtube-editor. Preserve upstream attribution and the MIT license.

## Local setup

Install Python 3.10+, Node.js 18+, FFmpeg and FFprobe. Create a Python virtual environment and install requirements.txt. In remotion/, run npm install and npm run gen.

## Changes

Create a branch, keep changes focused, and describe reproduction steps and expected behavior. Run:

```sh
python -m compileall -q tools
python -m unittest discover -s tests -v
```

For visual changes, preview with npm run studio in remotion/. Do not commit credentials, private recordings or media without redistribution rights. For Freesound assets retain creator, source URL and license information.

Open a pull request with test results and any known limitations.
