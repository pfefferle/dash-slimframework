# dash-slimframework

dash-slimframework is a docset for [Dash](https://kapeli.com/dash) with the [documentation](https://www.slimframework.com/docs/v4/) of the Slim Framework 4.

![](screenshot.png)

## Installing

Open the preferences of Dash, switch to `Downloads`, click `+` and enter the feed URL
`https://raw.githubusercontent.com/pfefferle/dash-slimframework/master/Slim_Framework.xml`.

## Build

The build needs git and Python 3 with the packages from `requirements.txt` (`$ pip install -r requirements.txt`).

`$ ./build.py` downloads the documentation to `cache`, generates `Slim_Framework.docset` and packs `Slim_Framework.tgz`. With `--cached` it uses the documentation of the last download.

New pages are added automatically.

## Release

The "Release docset" workflow checks for a new version of [Slim 4](https://github.com/slimphp/Slim/releases) every day. If there is one, it builds the docset from the latest documentation, creates the GitHub release with the same version and updates `Slim_Framework.xml` and the old feed `SlimFramework.xml`, so that Dash offers the update.

To release a version by hand, run the workflow on the `master` branch. Without a version it uses the latest one of Slim 4. On any other branch, the workflow only builds the docset and attaches it to the run.

## Licenses

The documentation is published under [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/).
