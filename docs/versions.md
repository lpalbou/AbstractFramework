# Versions in this release

`abstractframework` 0.15.0 installs the packages below at exactly these versions. Use this page to
check what a release contains, or to match an app or terminal tool to the release you run.

- To see what is installed on your machine, run `abstractframework doctor`
  ([API](api.md#abstractframework-doctor)) or open **About** in any app.
- For what each package is, see the [package map](README.md#package-map-by-layer).
- For how to install or upgrade, see [Install](install.md).

The Python meta-package pins its component distributions with `==`. Browser apps and
shared npm libraries are listed separately; only apps are launchable. Rust tools retain
the dependency versions in their published lockfiles.

| Registry | Package | Version |
|---|---|---|
| PyPI | `abstractcore` | 2.41.0 |
| PyPI | `AbstractRuntime` | 0.22.1 |
| PyPI | `abstractagent` | 0.7.0 |
| PyPI | `abstractgateway` | 0.26.0 |
| PyPI | `abstractskill` | 0.3.13 |
| PyPI | `AbstractMemory` | 0.5.2 |
| PyPI | `abstractsemantics` | 0.0.5 |
| PyPI | `abstractvoice` | 0.21.1 |
| PyPI | `abstractvision` | 0.3.39 |
| PyPI | `abstractmusic` | 0.1.17 |
| PyPI | `abstract3d` | 0.3.2 |
| PyPI | `abstractassistant` | 0.20.0 |
| PyPI | `abstractcamera` | 0.2.1 |
| PyPI | `abstractavatar` | 0.2.0 |
| PyPI | `abstractnote` | 0.3.1 |
| npm app | `@abstractframework/flow` | 0.14.2 |
| npm app | `@abstractframework/code` | 0.16.4 |
| npm app | `@abstractframework/observer` | 0.14.0 |
| npm app | `@abstractframework/continuum` | 0.8.1 |
| npm app | `@abstractframework/entity` | 0.12.2 |
| npm app | `@abstractframework/note` | 0.3.1 |
| npm app | `@abstractframework/assistant` | 0.3.0 |
| npm library | `@abstractframework/app-server` | 0.1.13 |
| npm library | `@abstractframework/ui-kit` | 0.9.30 |
| npm library | `@abstractframework/panel-chat` | 0.9.15 |
| npm library | `@abstractframework/monitor-active-memory` | 0.2.2 |
| npm library | `@abstractframework/monitor-flow` | 0.1.10 |
| npm library | `@abstractframework/monitor-gpu` | 0.1.10 |
| npm library | `@abstractframework/monitor-memory` | 0.1.10 |
| crates.io | `abstractgateway-console` | 0.18.1 |
| crates.io | `abstractcore-console` | 0.8.1 |
| crates.io | `abstractcode` | 0.16.0 |
| crates.io | `abstracttui` | 0.10.0 |
| crates.io | `abstractavatar` | 0.2.0 |
| crates.io | `abstracttui-graph` | 0.9.0 |
| crates.io | `abstracttui-mermaid` | 0.9.0 |

Notes, Camera and the Python Avatar binding are included in the Python profile. Browser
apps and terminal tools install separately through npm and crates.io. Shared npm library
versions record this release matrix; they are not independent applications. On platforms
without a compatible Avatar wheel, installing its source distribution requires Rust 1.87+.

See [Install](install.md) for the full install chooser, `uv`/venv guidance,
