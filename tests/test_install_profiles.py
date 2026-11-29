from __future__ import annotations

import json
import os
import re
import subprocess
import tomllib
from pathlib import Path
from typing import Iterable

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _version_from_regex(path: Path, pattern: str) -> str:
    match = re.search(pattern, path.read_text(encoding="utf-8"), flags=re.MULTILINE)
    assert match is not None
    return match.group(1)


def _dependency_version(dependencies: Iterable[str], name: str) -> str:
    normalized = name.lower()
    for dep in dependencies:
        base = dep.split(";", 1)[0].strip()
        if "==" not in base:
            continue
        dep_name, version = base.split("==", 1)
        dep_name = dep_name.split("[", 1)[0].lower()
        if dep_name == normalized:
            return version.strip()
    raise AssertionError(f"Missing pinned dependency for {name}")


def _release_versions() -> dict[str, str]:
    namespace: dict[str, object] = {}
    source = ROOT / "abstractframework" / "__init__.py"
    exec(source.read_text(encoding="utf-8"), namespace)
    return dict(namespace["RELEASE_VERSIONS"])  # type: ignore[index]


def test_framework_profiles_expose_only_apple_gpu_extras() -> None:
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    opt = pyproject["project"]["optional-dependencies"]

    assert set(opt.keys()) == {"apple", "gpu"}


def test_framework_profile_pins_match_release_versions() -> None:
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    deps: list[str] = pyproject["project"]["dependencies"]
    opt = pyproject["project"]["optional-dependencies"]
    release_versions = _release_versions()

    from abstractframework import PACKAGE_DISTRIBUTIONS

    assert set(PACKAGE_DISTRIBUTIONS) == set(release_versions)
    for name, version in release_versions.items():
        assert _dependency_version(deps, PACKAGE_DISTRIBUTIONS[name]) == version

    assert f"abstractgateway[apple]=={release_versions['abstractgateway']}" in opt["apple"]
    assert any(
        dep.startswith(f"abstractassistant[apple]=={release_versions['abstractassistant']}")
        for dep in opt["apple"]
    )

    assert f"abstractgateway[gpu]=={release_versions['abstractgateway']}" in opt["gpu"]
    assert f"abstractassistant[gpu]=={release_versions['abstractassistant']}" in opt["gpu"]


def test_framework_profile_pins_match_sibling_repo_versions_when_available() -> None:
    required_paths = [
        ROOT / "abstractcore" / "abstractcore" / "utils" / "version.py",
        ROOT / "abstractruntime" / "pyproject.toml",
        ROOT / "abstractagent" / "pyproject.toml",
        ROOT / "abstractgateway" / "pyproject.toml",
        ROOT / "abstractflow" / "package.json",
        ROOT / "abstractcode" / "tui" / "Cargo.toml",
        ROOT / "abstractassistant" / "pyproject.toml",
    ]
    missing = [path for path in required_paths if not path.exists()]
    if missing:
        pytest.skip("Sibling package checkouts are not present in this standalone checkout.")

    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    deps: list[str] = pyproject["project"]["dependencies"]
    opt = pyproject["project"]["optional-dependencies"]

    core_version = _version_from_regex(
        ROOT / "abstractcore" / "abstractcore" / "utils" / "version.py",
        r'__version__\s*=\s*"([^"]+)"',
    )
    runtime_version = _version_from_regex(
        ROOT / "abstractruntime" / "pyproject.toml",
        r'^\s*version\s*=\s*"([^"]+)"\s*$',
    )
    agent_version = _version_from_regex(
        ROOT / "abstractagent" / "pyproject.toml",
        r'^\s*version\s*=\s*"([^"]+)"\s*$',
    )
    gateway_version = _version_from_regex(
        ROOT / "abstractgateway" / "pyproject.toml",
        r'^\s*version\s*=\s*"([^"]+)"\s*$',
    )
    flow_version = json.loads((ROOT / "abstractflow" / "package.json").read_text(encoding="utf-8"))[
        "version"
    ]
    code_version = _version_from_regex(
        ROOT / "abstractcode" / "tui" / "Cargo.toml",
        r'^\s*version\s*=\s*"([^"]+)"\s*$',
    )
    assistant_version = _version_from_regex(
        ROOT / "abstractassistant" / "pyproject.toml",
        r'^\s*version\s*=\s*"([^"]+)"\s*$',
    )

    assert f"abstractcore=={core_version}" in deps
    assert f"AbstractRuntime=={runtime_version}" in deps
    assert f"abstractagent=={agent_version}" in deps
    assert f"abstractgateway=={gateway_version}" in deps
    # AbstractCode ships as the crate `abstractcode` and the npm package
    # `@abstractframework/code`, not as a Python distribution, so the
    # meta-package must NOT pin it.
    assert not any(dep.startswith("abstractcode==") for dep in deps), (
        "abstractcode is no longer a PyPI distribution; drop the pin"
    )
    assert code_version, "expected a version in abstractcode/tui/Cargo.toml"
    assert f"abstractassistant=={assistant_version}" in deps

    assert f"abstractgateway[apple]=={gateway_version}" in opt["apple"]
    assert any(
        dep.startswith(f"abstractassistant[apple]=={assistant_version}")
        for dep in opt["apple"]
    )

    assert f"abstractgateway[gpu]=={gateway_version}" in opt["gpu"]
    assert f"abstractassistant[gpu]=={assistant_version}" in opt["gpu"]
    from abstractframework import NPM_RELEASE_VERSIONS

    assert NPM_RELEASE_VERSIONS["@abstractframework/flow"] == flow_version


def _vtuple(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def test_framework_profiles_inherit_runtime_pdf_stack() -> None:
    runtime_pyproject = ROOT / "abstractruntime" / "pyproject.toml"
    gateway_pyproject = ROOT / "abstractgateway" / "pyproject.toml"
    if not runtime_pyproject.exists() or not gateway_pyproject.exists():
        pytest.skip("Sibling Runtime/Gateway checkouts are not present in this standalone checkout.")

    root_project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
    gateway_project = tomllib.loads(gateway_pyproject.read_text(encoding="utf-8"))["project"]
    runtime_project = tomllib.loads(runtime_pyproject.read_text(encoding="utf-8"))["project"]

    root_deps = "\n".join(root_project["dependencies"])
    root_apple = "\n".join(root_project["optional-dependencies"]["apple"])
    root_gpu = "\n".join(root_project["optional-dependencies"]["gpu"])
    gateway_deps = "\n".join(gateway_project["dependencies"])
    gateway_apple = "\n".join(gateway_project["optional-dependencies"]["apple"])
    gateway_gpu = "\n".join(gateway_project["optional-dependencies"]["gpu"])
    runtime_deps = "\n".join(runtime_project["dependencies"])

    release_versions = _release_versions()
    runtime_version = release_versions["abstractruntime"]
    gateway_version = release_versions["abstractgateway"]

    assert f"AbstractRuntime=={runtime_version}" in root_deps
    assert f"abstractgateway[apple]=={gateway_version}" in root_apple
    assert f"abstractgateway[gpu]=={gateway_version}" in root_gpu
    # The pinned Gateway must accept the pinned Runtime in every profile: an exact pin (gateway
    # 0.22.0 and later) names the same version; a floor is at or below the pin.
    for deps, extra in ((gateway_deps, ""), (gateway_apple, "[apple]"), (gateway_gpu, "[gpu]")):
        exact = re.search(rf"^AbstractRuntime{re.escape(extra)}==([0-9.]+)", deps, flags=re.M | re.I)
        if exact:
            assert exact.group(1) == runtime_version, (
                f"gateway pins AbstractRuntime{extra}=={exact.group(1)}, the release pins {runtime_version}"
            )
            continue
        floor = re.search(rf"^AbstractRuntime{re.escape(extra)}>=([0-9.]+)", deps, flags=re.M | re.I)
        assert floor, f"gateway declares no AbstractRuntime{extra} pin or >= floor"
        assert _vtuple(floor.group(1)) <= _vtuple(runtime_version), (
            f"gateway AbstractRuntime{extra}>={floor.group(1)} refuses the pinned {runtime_version}"
        )
    assert "pypdf<7.0.0,>=6.0.0" in runtime_deps
    assert "reportlab<5.0.0,>=4.0.0" in runtime_deps


def test_generated_install_manifest_matches_checked_in_manifest() -> None:
    from abstractframework.install_manifest import build_install_manifest, manifest_json

    manifest_path = ROOT / "docs" / "installers" / "install-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    assert manifest == build_install_manifest()
    assert manifest_path.read_text(encoding="utf-8") == manifest_json()


def test_install_manifest_profiles_are_generated_from_root_pins() -> None:
    from abstractframework import NPM_RELEASE_VERSIONS
    from abstractframework.install_manifest import build_install_manifest

    manifest = build_install_manifest()
    profiles = {item["id"]: item for item in manifest["profiles"]}
    packages = {item["id"]: item for item in manifest["python_packages"]}
    npm_apps = {item["package"]: item for item in manifest["npm_apps"]}
    release_versions = _release_versions()
    framework_version = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))[
        "project"
    ]["version"]

    assert set(profiles) == {"light", "apple", "gpu"}
    assert profiles["light"]["pip_requirements"] == [f"abstractframework=={framework_version}"]
    assert profiles["apple"]["pip_requirements"] == [
        f"abstractframework[apple]=={framework_version}"
    ]
    assert profiles["gpu"]["pip_requirements"] == [f"abstractframework[gpu]=={framework_version}"]
    assert profiles["light"]["local_inference"] is False
    assert profiles["apple"]["local_inference"] is True
    assert profiles["gpu"]["local_inference"] is True

    for package_id, version in release_versions.items():
        assert packages[package_id]["version"] == version

    for package_name, version in NPM_RELEASE_VERSIONS.items():
        assert npm_apps[package_name]["version"] == version


def test_cli_manifest_check_and_doctor_report() -> None:
    from abstractframework.cli import build_doctor_report, main

    assert (
        main(["manifest", "--check", str(ROOT / "docs" / "installers" / "install-manifest.json")])
        == 0
    )

    report = build_doctor_report(include_environment=False)
    assert report["abstractframework"] == tomllib.loads(
        (ROOT / "pyproject.toml").read_text(encoding="utf-8")
    )["project"]["version"]
    assert {check["status"] for check in report["checks"]} <= {"ok", "warn", "error", "info"}


# --- bootstrap installers, manifest v2 and doctor (WS5) ---------------------------------------


def test_manifest_bootstrap_section_pins_the_released_gateway() -> None:
    from abstractframework.install_manifest import build_install_manifest

    manifest = build_install_manifest()
    bootstrap = manifest["bootstrap"]
    release_versions = _release_versions()

    assert manifest["schema_version"] == 2
    assert bootstrap["gateway_version"] == release_versions["abstractgateway"]
    assert bootstrap["python"] == "3.12"
    assert bootstrap["profile_extras"] == {"light": [], "apple": ["apple"], "gpu": ["gpu"]}
    assert bootstrap["scripts"]["unix"]["url"].endswith("/scripts/install.sh")
    assert bootstrap["scripts"]["windows"]["url"].endswith("/scripts/install.ps1")
    assert "| sh" in bootstrap["scripts"]["unix"]["one_liner"]
    assert "-ExecutionPolicy ByPass" in bootstrap["scripts"]["windows"]["one_liner"]
    for flag in bootstrap["flags"]:
        assert flag["sh"].startswith("--") and flag["ps"].startswith("-")


def test_manifest_post_install_is_console_first() -> None:
    from abstractframework.install_manifest import build_install_manifest

    post = build_install_manifest()["post_install"]
    assert post["entrypoint"] == "console"
    assert post["gateway"][:2] == ["abstractgateway", "serve"]
    assert "127.0.0.1" in post["gateway"]
    assert post["console_url"].endswith("/console")
    assert post["claim"] == ["abstractgateway-config", "claim-url"]
    assert post["claim_fallback"]["token_file"].endswith("auth/bootstrap-admin-token")
    # The old config front door must not come back: the console configures providers.
    assert "core_config" not in post
    assert all(cmd[:2] == ["npx", "-y"] for cmd in post["apps"])


def test_manifest_validates_against_schema() -> None:
    jsonschema = pytest.importorskip("jsonschema")
    schema = json.loads(
        (ROOT / "docs" / "installers" / "install-manifest.schema.json").read_text(encoding="utf-8")
    )
    manifest = json.loads(
        (ROOT / "docs" / "installers" / "install-manifest.json").read_text(encoding="utf-8")
    )
    jsonschema.validate(manifest, schema)
    broken = dict(manifest)
    broken.pop("bootstrap")
    with pytest.raises(jsonschema.ValidationError):
        jsonschema.validate(broken, schema)


def _script_pins(text: str) -> dict[str, str]:
    pins: dict[str, str] = {}
    for line in text.splitlines():
        parts = line.split()
        if len(parts) == 3:
            pins[f"{parts[0]}:{parts[1]}"] = parts[2]
    return pins


def test_bootstrap_scripts_embed_the_manifest_pins() -> None:
    import subprocess

    from abstractframework import NPM_RELEASE_VERSIONS
    from abstractframework.install_manifest import build_install_manifest

    manifest = build_install_manifest()
    out = subprocess.run(
        ["sh", str(ROOT / "scripts" / "install.sh"), "--print-versions"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    sh_pins = _script_pins(out)
    assert sh_pins["pypi:abstractgateway"] == manifest["bootstrap"]["gateway_version"]
    for package, version in NPM_RELEASE_VERSIONS.items():
        assert sh_pins[f"npm:{package}"] == version

    ps1 = (ROOT / "scripts" / "install.ps1").read_text(encoding="utf-8")
    match = re.search(r"^\$AfGatewayPinDefault = '([^']+)'", ps1, flags=re.MULTILINE)
    assert match and match.group(1) == manifest["bootstrap"]["gateway_version"]
    ps_apps = re.search(r"^\$AfNpmApps = @\((.*)\)$", ps1, flags=re.MULTILINE)
    assert ps_apps is not None
    for package, version in NPM_RELEASE_VERSIONS.items():
        assert f"'{package}@{version}'" in ps_apps.group(1)
    sh_crates = {k: v for k, v in sh_pins.items() if k.startswith("crates:")}
    for key, version in sh_crates.items():
        assert f"'{key.split(':', 1)[1]}@{version}'" in ps1


def test_bootstrap_script_crates_match_crate_release_versions() -> None:
    import subprocess

    from abstractframework import CRATE_RELEASE_VERSIONS

    out = subprocess.run(
        ["sh", str(ROOT / "scripts" / "install.sh"), "--print-versions"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    sh_crates = {
        key.split(":", 1)[1]: version
        for key, version in _script_pins(out).items()
        if key.startswith("crates:")
    }
    # The terminal console and AbstractCode's terminal client (both default) are exactly these two crates.
    assert set(sh_crates) == {"abstractgateway-console", "abstractcode"}
    for crate, version in sh_crates.items():
        assert CRATE_RELEASE_VERSIONS[crate] == version


def test_install_sh_reads_the_pin_from_the_manifest(tmp_path: Path) -> None:
    import subprocess

    manifest = tmp_path / "install-manifest.json"
    manifest.write_text('{\n  "bootstrap": {\n    "gateway_version": "9.9.9"\n  }\n}\n')
    out = subprocess.run(
        [
            "sh", str(ROOT / "scripts" / "install.sh"), "--print", "--profile", "light",
            "--port", "18999", "--manifest", str(manifest), "--no-tray",
        ],
        check=True,
        capture_output=True,
        text=True,
        env={"HOME": str(tmp_path), "PATH": "/usr/bin:/bin:/usr/sbin:/sbin", "TERM": "dumb"},
    ).stdout
    assert "abstractgateway==9.9.9" in out
    assert "nothing was changed" in out
    assert not (tmp_path / ".local").exists(), "--print must not install anything"


# --- prebuilt wheels only: no C compiler / Xcode tools needed --------------------------------

_COMPILED_EXTRAS = ["stable-diffusion-cpp-python", "aec-audio-processing"]
_ALWAYS = ["webrtcvad; sys_platform == 'never'", "vllm>=0.6.0,<1.0.0; sys_platform == 'linux'"]
_DEFAULT_OVERRIDES = _ALWAYS + [f"{p}; sys_platform == 'never'" for p in _COMPILED_EXTRAS]
_NO_GGUF_OVERRIDES = _DEFAULT_OVERRIDES + ["llama-cpp-python; sys_platform == 'never'"]
_NO_BUILD = ["webrtcvad", "vllm", *_COMPILED_EXTRAS, "llama-cpp-python"]
_SKIPPED = "Skipped compiled extras (stable-diffusion.cpp, echo cancellation): re-run with {flag} after installing a C compiler."
# install.ps1: aec-audio-processing has Windows wheels for cp311-cp313 (root backlog 0988).
_PS1_COMPILED_EXTRAS = ["stable-diffusion-cpp-python"]
_PS1_DEFAULT_OVERRIDES = _ALWAYS + [f"{p}; sys_platform == 'never'" for p in _PS1_COMPILED_EXTRAS]
_PS1_NO_BUILD = ["webrtcvad", "vllm", *_PS1_COMPILED_EXTRAS, "llama-cpp-python"]
_PS1_SKIPPED = "Skipped compiled extras (stable-diffusion.cpp): re-run with {flag} after installing a C compiler."
_GGUF_SKIPPED = "GGUF (llama.cpp) skipped: no prebuilt wheel for this machine; re-run with {flag} after installing a C compiler"
_LLAMA = "https://abetlen.github.io/llama-cpp-python/whl"


def _release_matrix() -> list[str]:
    """The release's Python packages in the gateway's environment, exact (install-manifest.json
    python_packages minus the gateway, which is the tool's own requirement, and the Assistant,
    a separate app): what the installer passes to uv as constraints."""
    manifest = json.loads((ROOT / "docs" / "installers" / "install-manifest.json").read_text(encoding="utf-8"))
    return [f"{p['distribution']}=={p['version']}" for p in manifest["python_packages"]
            if p["id"] not in ("abstractgateway", "abstractassistant")]


def _voice_req() -> str:
    """The voice requirement a release install passes to uv: abstractvoice's extras with its matrix pin
    (uv then names a missing abstractvoice in its exact-pin form; tests/test_install_index_lag.py)."""
    pin = next(c.split("==", 1)[1] for c in _release_matrix() if c.startswith("abstractvoice=="))
    return f"abstractvoice[supertonic,stt]=={pin}"


def _fake_bin(tmp_path: Path, *, compiler: bool, machine: str | None = None) -> Path:
    """xcode-select/cc stubs (`compiler=False` simulates a Mac without Xcode CLT) and an
    optional `uname -m` override to simulate another CPU."""
    fake = tmp_path / "fakebin"
    fake.mkdir(parents=True)
    for name in ("xcode-select", "cc"):
        if name == "cc" and not compiler:
            continue
        stub = fake / name
        stub.write_text(f"#!/bin/sh\nexit {0 if compiler else 2}\n")
        stub.chmod(0o755)
    if machine:
        uname = fake / "uname"
        real = __import__("shutil").which("uname")
        uname.write_text(f'#!/bin/sh\ncase "$1" in -m) echo {machine} ;; *) {real} "$@" ;; esac\n')
        uname.chmod(0o755)
    return fake


def _host() -> tuple[str, str, str]:
    """(profile with local engines, expected llama.cpp pin, wheel kind) for this machine."""
    import platform
    import sys

    machine = platform.machine()
    if sys.platform == "darwin" and machine == "arm64":
        return "apple", "0.3.28", "metal"
    if sys.platform.startswith("linux") and machine in ("x86_64", "aarch64"):
        return "gpu", "0.3.36", "cpu"
    pytest.skip("install.sh wheel selection is tested on Apple Silicon and glibc Linux")


def _install_sh_print(tmp_path: Path, *extra: str, profile: str | None = None, compiler: bool = True,
                      machine: str | None = None) -> subprocess.CompletedProcess[str]:
    fake = _fake_bin(tmp_path, compiler=compiler, machine=machine)
    return subprocess.run(
        ["sh", str(ROOT / "scripts" / "install.sh"), "--print", "--profile", profile or _host()[0], "--port", "18999", *extra],
        capture_output=True,
        text=True,
        env={"HOME": str(tmp_path), "PATH": f"{fake}:/usr/bin:/bin:/usr/sbin:/sbin", "TERM": "dumb"},
    )


def _printed_block(out: str, marker: str) -> list[str]:
    lines = out.splitlines()
    head = next(i for i, line in enumerate(lines) if marker in line)
    block = []
    for line in lines[head + 1:]:
        if not line.startswith("      "):
            break
        block.append(line.strip())
    return block


def _printed_overrides(out: str) -> list[str]:
    return _printed_block(out, "uv-overrides.txt (written at install time")


def _install_line(out: str) -> str:
    return next(line for line in out.splitlines() if " tool install --python 3.12 " in line)


@pytest.mark.parametrize("profile", ["light", "local"])
def test_install_sh_default_takes_llama_cpp_from_the_prebuilt_wheel(tmp_path: Path, profile: str) -> None:
    local, pin, kind = _host()
    proc = _install_sh_print(tmp_path, profile=local if profile == "local" else "light", compiler=False)
    assert proc.returncode == 0, proc.stderr
    out = proc.stdout
    assert _printed_overrides(out) == _DEFAULT_OVERRIDES
    assert _printed_block(out, "uv-constraints.txt:") == [*_release_matrix(), f"llama-cpp-python=={pin}"]
    install = _install_line(out)
    # uv splits --overrides/--constraints values at whitespace (macOS "Application
    # Support"), so the install runs from the data dir with relative file names
    assert install.lstrip().startswith("$ cd ")
    assert "--with 'webrtcvad-wheels>=2.0.14'" in install
    assert (
        f"--with '{_voice_req()}' --with llama-cpp-python=={pin} --constraints uv-constraints.txt "
        f"--find-links {_LLAMA}/{kind}/llama-cpp-python/ --overrides uv-overrides.txt "
    ) in install
    assert " ".join(f"--no-build-package {p}" for p in _NO_BUILD) in install
    assert re.search(r" '?abstractgateway(\[[a-z,]+\])?==[^\s']+'?$", install.rstrip()), install
    assert f"GGUF:       llama-cpp-python {pin} ({kind} wheel from {_LLAMA}/{kind}/llama-cpp-python/)" in out
    assert "it is retried without it" in out
    assert (_SKIPPED.format(flag="--full") in out) == (profile == "local")
    assert not (tmp_path / "Library").exists() and not (tmp_path / ".local").exists()


def test_install_sh_skips_gguf_where_no_wheel_exists(tmp_path: Path) -> None:
    _host()
    proc = _install_sh_print(tmp_path, profile="light", compiler=False, machine="riscv64")
    assert proc.returncode == 0, proc.stderr
    out = proc.stdout
    assert _GGUF_SKIPPED.format(flag="--full") in out
    assert _printed_overrides(out) == _NO_GGUF_OVERRIDES
    install = _install_line(out)
    assert "--find-links" not in install
    # No llama.cpp pin: the constraints are the release matrix alone.
    assert _printed_block(out, "uv-constraints.txt:") == _release_matrix()
    assert "--with 'webrtcvad-wheels>=2.0.14'" in install
    assert f"--with '{_voice_req()}' --constraints uv-constraints.txt --overrides uv-overrides.txt " in install
    assert "GGUF:       skipped (no prebuilt wheel for " in out


def test_install_sh_retries_without_llama_cpp_when_the_wheel_fails(tmp_path: Path) -> None:
    """A real (non --print) run against a fake uv whose install fails when it is given the
    llama.cpp wheel source: the script must warn, retry without llama-cpp-python, succeed."""
    _host()
    fake = _fake_bin(tmp_path, compiler=False)
    tool_bin = tmp_path / "toolbin"
    calls = tmp_path / "uv-calls.log"
    uv = fake / "uv"
    uv.write_text(
        "#!/bin/sh\n"
        f'echo "$*" >> "{calls}"\n'
        'case "$1 $2" in\n'
        '  "--version "*) echo "uv 0.0.0" ;;\n'
        f'  "tool dir") echo "{tool_bin}" ;;\n'
        '  "tool install")\n'
        '    for a in "$@"; do [ "$a" = --find-links ] && { echo "simulated: no wheel" >&2; exit 2; }; done\n'
        # The gateway command must start (`--help` exits 0): install.sh checks it after the install.
        f'    mkdir -p "{tool_bin}" && printf "#!/bin/sh\\nexit 0\\n" > "{tool_bin}/abstractgateway" && chmod +x "{tool_bin}/abstractgateway" ;;\n'
        "esac\n"
        "exit 0\n"
    )
    uv.chmod(0o755)
    proc = subprocess.run(
        ["sh", str(ROOT / "scripts" / "install.sh"), "--profile", "light", "--port", "18998",
         "--no-start", "--no-service", "--no-open", "--no-modify-path",
         # The gateway install step only: never fetch rustup or build crates from crates.io here.
         "--no-console", "--no-code-cli"],
        capture_output=True, text=True,
        env={"HOME": str(tmp_path), "PATH": f"{fake}:/usr/bin:/bin:/usr/sbin:/sbin", "TERM": "dumb",
             "XDG_DATA_HOME": str(tmp_path / "data")},
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    installs = [line for line in calls.read_text().splitlines() if line.startswith("tool install ")]
    # 1. both extras (fails) → 2. without voice, in case voice was the culprit (fails) →
    # 3. without the llama.cpp wheel, voice restored (succeeds): voice is not lost to a GGUF failure.
    assert len(installs) == 3
    assert "--find-links" in installs[0] and "abstractvoice[supertonic,stt]" in installs[0]
    assert "--find-links" in installs[1] and "abstractvoice[" not in installs[1]
    assert "--find-links" not in installs[2] and "abstractvoice[supertonic,stt]" in installs[2]
    assert "Voice:      Supertonic (text-to-speech) and Whisper (speech-to-text), local on CPU" in proc.stdout
    assert _GGUF_SKIPPED.format(flag="--full") in proc.stdout
    assert "GGUF:       skipped (the prebuilt " in proc.stdout
    overrides = next((tmp_path / "data").rglob("uv-overrides.txt")) if (tmp_path / "data").exists() else next(tmp_path.rglob("uv-overrides.txt"))
    assert overrides.read_text().splitlines() == _NO_GGUF_OVERRIDES


def test_install_sh_repairs_a_gateway_command_that_does_not_start(tmp_path: Path) -> None:
    """An interrupted or damaged earlier install: uv reports the tool as installed (and does
    nothing), but the command fails. install.sh must notice, reinstall with --reinstall, and
    say it repaired it."""
    _host()
    fake = _fake_bin(tmp_path, compiler=False)
    tool_bin = tmp_path / "toolbin"
    calls = tmp_path / "uv-calls.log"
    uv = fake / "uv"
    uv.write_text(
        "#!/bin/sh\n"
        f'echo "$*" >> "{calls}"\n'
        'case "$1 $2" in\n'
        '  "--version "*) echo "uv 0.0.0" ;;\n'
        f'  "tool dir") echo "{tool_bin}" ;;\n'
        '  "tool list") echo "abstractgateway v0.3.0" ;;\n'
        '  "tool install")\n'
        '    rc=1; for a in "$@"; do [ "$a" = --reinstall ] && rc=0; done\n'
        f'    mkdir -p "{tool_bin}" && printf "#!/bin/sh\\nexit $rc\\n" > "{tool_bin}/abstractgateway" && chmod +x "{tool_bin}/abstractgateway" ;;\n'
        "esac\n"
        "exit 0\n"
    )
    uv.chmod(0o755)
    proc = subprocess.run(
        ["sh", str(ROOT / "scripts" / "install.sh"), "--profile", "light", "--port", "18998",
         "--no-start", "--no-service", "--no-open", "--no-modify-path",
         # The gateway install step only: never fetch rustup or build crates from crates.io here.
         "--no-console", "--no-code-cli"],
        capture_output=True, text=True,
        env={"HOME": str(tmp_path), "PATH": f"{fake}:/usr/bin:/bin:/usr/sbin:/sbin", "TERM": "dumb",
             "XDG_DATA_HOME": str(tmp_path / "data")},
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    installs = [line for line in calls.read_text().splitlines() if line.startswith("tool install ")]
    assert "--reinstall" not in installs[0] and "--reinstall" in installs[-1]
    assert "the installed gateway does not start" in proc.stdout
    assert "abstractgateway 0.3.0 repaired (reinstalled in place)" in proc.stdout


def test_install_sh_full_builds_the_compiled_extras(tmp_path: Path) -> None:
    proc = _install_sh_print(tmp_path, "--full", compiler=True)
    assert proc.returncode == 0, proc.stderr
    out = proc.stdout
    assert _printed_overrides(out) == _ALWAYS
    install = _install_line(out)
    assert f"--with llama-cpp-python --constraints uv-constraints.txt --overrides uv-overrides.txt --no-build-package webrtcvad --no-build-package vllm {_REFRESH} {_CLI_FROM} 'abstractgateway[" in install
    assert "--find-links" not in install
    for pkg in _COMPILED_EXTRAS:
        assert pkg not in install
    assert "Skipped compiled extras" not in out
    assert "GGUF:       llama-cpp-python built from source (--full)" in out


def test_install_sh_full_stops_without_a_compiler(tmp_path: Path) -> None:
    import sys

    if sys.platform != "darwin":
        pytest.skip("simulating a missing compiler needs the macOS xcode-select probe")
    proc = _install_sh_print(tmp_path, "--full", compiler=False)
    assert proc.returncode != 0
    assert "xcode-select --install" in proc.stderr
    assert " tool install " not in proc.stdout


def test_install_sh_builds_the_terminal_console_by_default(tmp_path: Path) -> None:
    from abstractframework import CRATE_RELEASE_VERSIONS

    pin = CRATE_RELEASE_VERSIONS["abstractgateway-console"]
    proc = _install_sh_print(tmp_path, "--no-tray", profile="light", compiler=True)
    assert proc.returncode == 0, proc.stderr
    out = proc.stdout
    # Next to `abstractgateway`: --root is the parent of the uv tool bin dir (~/.local/bin).
    assert f"install --locked --force --root {tmp_path}/.local abstractgateway-console --version {pin}" in out
    terminal = next(line for line in out.splitlines() if line.lstrip().startswith("Terminal:"))
    # The token is a launch flag (--token), never an environment variable; a dry run has no
    # token yet, so the command names the file it will be read from.
    assert "ABSTRACTGATEWAY_AUTH_TOKEN" not in terminal
    assert "abstractgateway-console --gateway-url http://127.0.0.1:18999 --token <admin token: cat " in terminal
    # The path is shell-quoted only when it needs it (macOS "Application Support").
    assert re.search(r"auth/bootstrap-admin-token'?>$", terminal.rstrip())


def test_install_sh_no_console_skips_it(tmp_path: Path) -> None:
    proc = _install_sh_print(tmp_path, "--no-console", "--no-tray", profile="light", compiler=True)
    assert proc.returncode == 0, proc.stderr
    assert "abstractgateway-console --version" not in proc.stdout
    assert "rustup" not in proc.stdout
    assert "Terminal:   not installed (skipped with --no-console)" in proc.stdout


def test_install_sh_console_needs_a_compiler(tmp_path: Path) -> None:
    import sys

    if sys.platform != "darwin":
        pytest.skip("simulating a missing compiler needs the macOS xcode-select probe")
    proc = _install_sh_print(tmp_path, "--no-tray", profile="light", compiler=False)
    assert proc.returncode == 0, proc.stderr
    # One warning for both crates, and both summary rows say why.
    assert proc.stdout.count("the terminal console and AbstractCode's terminal client skipped: building it needs a C compiler: xcode-select --install") == 1
    assert "Code:       not installed (building it needs a C compiler: xcode-select --install)" in proc.stdout
    assert "cargo install" not in proc.stdout and "rustup" not in proc.stdout


# The packages in the gateway's uv tool env whose user commands the installer exposes
# (--with-executables-from), in this order. Left out on purpose: abstractruntime
# (abstractruntime-mcp-worker is an internal worker the runtime spawns) and abstractagent
# (react-agent is a deprecated stub that points at AbstractCode).
_CLI_PACKAGES = ["abstractcore", "abstractvoice", "abstractvision", "abstractmusic"]
_CLI_FROM = " ".join(f"--with-executables-from {p}" for p in _CLI_PACKAGES)
# uv revalidates the index for the gateway and the release matrix on every install (backlog 0987).
_REFRESH = " ".join(
    f"--refresh-package {p}"
    for p in ["abstractgateway", *[c.split("==")[0] for c in re.search(
        r'^AF_PY_MATRIX="([^"]+)"$', (ROOT / "scripts" / "install.sh").read_text(encoding="utf-8"), flags=re.M).group(1).split()]]
)
_BASE = "http://127.0.0.1:18999"


def _detail(out: str, label: str) -> str:
    return next(line for line in out.splitlines() if line.startswith(f"  {label}"))


def _sh_cli_executables(sh: str) -> dict[str, list[str]]:
    block = re.search(r"^af_cli_names\(\) \{.*?^\}", sh, flags=re.M | re.S)
    assert block, "install.sh defines af_cli_names()"
    return {m.group(1): m.group(2).split() for m in re.finditer(r'^\s+(\w+)\) echo "([^"]+)" ;;$', block.group(0), flags=re.M)}


def _fake_cargo(fake: Path) -> None:
    cargo = fake / "cargo"
    cargo.write_text('#!/bin/sh\n[ "$1" = --version ] && echo "cargo 1.90.0 (fake)"\nexit 0\n')
    cargo.chmod(0o755)


def test_install_sh_builds_the_code_cli_by_default_next_to_the_console(tmp_path: Path) -> None:
    from abstractframework import CRATE_RELEASE_VERSIONS

    pin = CRATE_RELEASE_VERSIONS["abstractcode"]
    proc = _install_sh_print(tmp_path, "--no-tray", profile="light")
    assert proc.returncode == 0, proc.stderr
    out = proc.stdout
    # The same cargo and the same --root as the terminal console: the same PATH folder.
    assert f"install --locked --force --root {tmp_path}/.local abstractgateway-console --version" in out
    assert f"install --locked --force --root {tmp_path}/.local abstractcode --version {pin}" in out
    code = _detail(out, "Code:")
    # Signed in once with the token given directly (never an environment variable, never saved by
    # the installer); no --gateway-url, so it follows the gateway pointer.
    assert code.startswith("  Code:       abstractcode   (sign in once: abstractcode login --token <admin token: cat ")
    assert code.endswith(">)") and "tui-command" not in out, "the removed `apps tui-command` is never printed"
    assert "--gateway-url" not in code and "ABSTRACTGATEWAY_AUTH_TOKEN" not in code
    assert "PLACEHOLDER" not in (ROOT / "scripts" / "install.sh").read_text(encoding="utf-8")


def test_install_sh_summary_never_names_the_removed_tui_command(tmp_path: Path) -> None:
    # `abstractgateway apps tui-command` was removed (AbstractGateway 0.25.0: `abstractcode` on the
    # gateway's computer signs in by itself); a custom data dir changes nothing in the Code line.
    proc = _install_sh_print(tmp_path, "--no-tray", "--data-dir", str(tmp_path / "gwdata"), profile="light")
    assert proc.returncode == 0, proc.stderr
    assert "tui-command" not in proc.stdout
    assert _detail(proc.stdout, "Code:").startswith("  Code:       abstractcode   (sign in once: abstractcode login --token ")
    for script in ("install.sh", "install.ps1"):
        assert "tui-command" not in (ROOT / "scripts" / script).read_text(encoding="utf-8"), script


def test_install_sh_with_code_cli_is_kept_as_an_alias_of_the_default(tmp_path: Path) -> None:
    default = _install_sh_print(tmp_path / "a", "--no-tray", profile="light")
    alias = _install_sh_print(tmp_path / "b", "--no-tray", "--with-code-cli", profile="light")
    assert alias.returncode == 0, alias.stderr
    # The same plan; only the free-disk reading may move between the two runs.
    def plan(out: str, home: Path) -> list[str]:
        return [line for line in out.replace(str(home), "H").splitlines() if "MB free" not in line]
    assert plan(default.stdout, tmp_path / "a") == plan(alias.stdout, tmp_path / "b")


def test_install_sh_no_code_cli_skips_only_it(tmp_path: Path) -> None:
    proc = _install_sh_print(tmp_path, "--no-tray", "--no-code-cli", profile="light")
    assert proc.returncode == 0, proc.stderr
    assert "abstractgateway-console --version" in proc.stdout
    assert "abstractcode --version" not in proc.stdout
    assert "Code:       not installed (skipped with --no-code-cli)" in proc.stdout


def test_install_sh_no_console_without_cargo_skips_the_code_cli(tmp_path: Path) -> None:
    proc = _install_sh_print(tmp_path, "--no-tray", "--no-console", profile="light")
    assert proc.returncode == 0, proc.stderr
    assert "cargo install" not in proc.stdout and "rustup" not in proc.stdout
    assert "Terminal:   not installed (skipped with --no-console)" in proc.stdout
    assert "Code:       not installed (skipped with --no-console: it adds no Rust, and no cargo was found)" in proc.stdout


def test_install_sh_no_console_with_cargo_still_builds_the_code_cli(tmp_path: Path) -> None:
    fake = tmp_path / "fakebin"
    proc = _install_sh_print(tmp_path, "--no-tray", "--no-console", profile="light")
    assert "abstractcode --version" not in proc.stdout
    _fake_cargo(fake)
    proc = subprocess.run(
        ["sh", str(ROOT / "scripts" / "install.sh"), "--print", "--profile", "light", "--port", "18999", "--no-tray", "--no-console"],
        capture_output=True, text=True,
        env={"HOME": str(tmp_path), "PATH": f"{fake}:/usr/bin:/bin:/usr/sbin:/sbin", "TERM": "dumb"},
    )
    assert proc.returncode == 0, proc.stderr
    assert "abstractgateway-console --version" not in proc.stdout
    assert f"{fake}/cargo install --locked --force --root {tmp_path}/.local abstractcode --version" in proc.stdout
    assert "rustup" not in proc.stdout


def test_install_sh_exposes_the_library_commands_by_default(tmp_path: Path) -> None:
    proc = _install_sh_print(tmp_path, "--no-tray", "--no-console", profile="light")
    assert proc.returncode == 0, proc.stderr
    assert f" {_CLI_FROM} " in _install_line(proc.stdout)
    alias = _install_sh_print(tmp_path / "alias", "--no-tray", "--no-console", "--with-core-cli", profile="light")
    assert f" {_CLI_FROM} " in _install_line(alias.stdout)


def test_install_sh_no_core_cli_exposes_only_the_gateway(tmp_path: Path) -> None:
    proc = _install_sh_print(tmp_path, "--no-tray", "--no-console", "--no-core-cli", profile="light")
    assert proc.returncode == 0, proc.stderr
    assert "--with-executables-from" not in _install_line(proc.stdout)
    assert "    abstractcore " not in proc.stdout
    assert "    abstractgateway-config " in proc.stdout


def test_install_sh_leaves_out_a_package_whose_command_name_is_taken(tmp_path: Path) -> None:
    # uv refuses the WHOLE install when an executable it would expose already exists
    # ("Executable already exists: judge"): a package whose name is taken is left out, and said so.
    taken = tmp_path / ".local" / "bin" / "judge"
    taken.parent.mkdir(parents=True)
    taken.write_text("#!/bin/sh\n")
    proc = _install_sh_print(tmp_path, "--no-tray", "--no-console", profile="light")
    assert proc.returncode == 0, proc.stderr
    line = _install_line(proc.stdout)
    assert "--with-executables-from abstractcore" not in line
    assert " ".join(f"--with-executables-from {p}" for p in _CLI_PACKAGES[1:]) in line
    assert f"abstractcore commands not exposed: {taken} already exists (another program's)" in proc.stdout


def test_install_sh_summary_names_every_command(tmp_path: Path) -> None:
    proc = _install_sh_print(tmp_path, "--no-tray", profile="light")
    assert proc.returncode == 0, proc.stderr
    block = _printed_block(proc.stdout, f"Commands (in {tmp_path}/.local/bin")
    names = [line.split()[0] for line in block]
    assert names == ["abstractgateway", "abstractgateway-config", "abstractgateway-console", "abstractcode", *_CLI_PACKAGES]
    config = next(line for line in block if line.startswith("abstractgateway-config "))
    # What `abstractgateway-config` is, from its subcommands (abstractgateway config_cli.py).
    for word in ("admin", "status", "claim-url", "set-default", "runtime settings"):
        assert word in config


def test_install_sh_cli_names_match_the_packages(tmp_path: Path) -> None:
    sh = (ROOT / "scripts" / "install.sh").read_text(encoding="utf-8")
    names = _sh_cli_executables(sh)
    assert list(names) == _CLI_PACKAGES
    assert re.search(rf'^AF_CLI_PACKAGES="{" ".join(_CLI_PACKAGES)}"$', sh, flags=re.M)
    # Never one of the gateway's own commands, nor a crate the installer builds.
    exposed = [n for ns in names.values() for n in ns]
    assert len(exposed) == len(set(exposed))
    assert not set(exposed) & {"abstractgateway", "abstractgateway-config", "abstractgateway-console", "abstractcode"}
    # Every name a package declares ([project.scripts] of the sibling checkout), since uv
    # exposes all of a package's executables or none. CI checks out the root repo alone.
    checked = 0
    for package, declared in names.items():
        pyproject = ROOT / package / "pyproject.toml"
        if not pyproject.exists():
            continue
        scripts = tomllib.loads(pyproject.read_text(encoding="utf-8"))["project"].get("scripts", {})
        assert sorted(declared) == sorted(scripts), f"{package}: install.sh lists {declared}, pyproject has {sorted(scripts)}"
        checked += 1
    if not checked:
        pytest.skip("no sibling package checkouts to compare the command names with")


def test_install_ps1_carries_the_same_cli_lists_and_flags() -> None:
    sh = (ROOT / "scripts" / "install.sh").read_text(encoding="utf-8")
    ps1 = (ROOT / "scripts" / "install.ps1").read_text(encoding="utf-8")
    block = re.search(r"^\$AfCliExecutables = \[ordered\]@\{(.*?)^\}", ps1, flags=re.M | re.S)
    assert block, "install.ps1 defines $AfCliExecutables"
    ps_names = {m.group(1): re.findall(r"'([^']+)'", m.group(2)) for m in re.finditer(r"^\s+'([\w-]+)' = @\(([^)]*)\)$", block.group(1), flags=re.M)}
    assert ps_names == _sh_cli_executables(sh)
    for param in ("[switch]$NoCodeCli", "[switch]$NoCoreCli", "[switch]$WithCodeCli", "[switch]$WithCoreCli"):
        assert param in ps1
    assert "'--with-executables-from', $p" in ps1
    assert "Code:       $(if ($codeOk -and $codeSignedIn)" in ps1
    # Both crates go to the parent of the uv tool bin folder, like install.sh; $roots.Code is the
    # one place that decides where abstractcode goes (build, version check, summary, uninstall).
    assert "$roots = Get-CrateRoots $toolBin" in ps1
    assert "@{ Spec = $AfCrateCodeCli; Root = $roots.Code; What = 'AbstractCode''s terminal client'" in ps1
    assert "Install-Crate 'the terminal console' $consoleName $consolePin $consoleExe $roots.Console" in ps1
    assert "Install-Crate 'AbstractCode''s terminal client' $codeName $codePin $codeExe $roots.Code" in ps1
    assert "$codeHave = Test-Crate $codeExe $codeName $codePin -AtLeast" in ps1
    assert "Write-Host \"  Sign in (terminal, once): $codeShown login --token $codeTok\"" in ps1
    assert "tuiCommand" not in ps1, "the removed `apps tui-command` line is gone"
    assert "PLACEHOLDER" not in ps1 and "AbstractCode (terminal): $codeCmd" not in ps1
    # A non-purge uninstall removes the terminal app gateways before 0.7.1 put in <data>\apps\bin
    # (only abstractcode, the gateway's one installable terminal app), and the folder when empty.
    assert "$staleApps = Join-Path $DataDir 'apps\\bin'" in ps1
    assert "foreach ($t in @('abstractcode')) {" in ps1


def test_install_sh_code_cli_target_is_one_variable(tmp_path: Path) -> None:
    # Where abstractcode goes is decided by CODE_ROOT alone: moving it is a one-line change that
    # the build, the summary and the command list all follow, and the console does not.
    sh = (ROOT / "scripts" / "install.sh").read_text(encoding="utf-8")
    line = '    CODE_ROOT="$CRATE_ROOT"\n'
    assert sh.count(line) == 1
    moved = tmp_path / "install.sh"
    moved.write_text(sh.replace(line, '    CODE_ROOT="$HOME/elsewhere"\n'), encoding="utf-8")
    fake = _fake_bin(tmp_path, compiler=True)
    proc = subprocess.run(
        ["sh", str(moved), "--print", "--profile", "light", "--port", "18999", "--no-tray"],
        capture_output=True, text=True,
        env={"HOME": str(tmp_path), "PATH": f"{fake}:/usr/bin:/bin:/usr/sbin:/sbin", "TERM": "dumb"},
    )
    assert proc.returncode == 0, proc.stderr
    out = proc.stdout
    assert f"install --locked --force --root {tmp_path}/.local abstractgateway-console --version" in out
    assert f"install --locked --force --root {tmp_path}/elsewhere abstractcode --version" in out
    assert _detail(out, "Code:").startswith(f"  Code:       {tmp_path}/elsewhere/bin/abstractcode   (sign in once: {tmp_path}/elsewhere/bin/abstractcode login --token ")
    assert f"      {tmp_path}/elsewhere/bin/abstractcode " in out
    (tmp_path / "elsewhere" / "bin").mkdir(parents=True)
    (tmp_path / "elsewhere" / "bin" / "abstractcode").write_text("#!/bin/sh\n")
    uninstall = subprocess.run(
        ["sh", str(moved), "--uninstall", "--print", "--yes"],
        capture_output=True, text=True,
        env={"HOME": str(tmp_path), "PATH": f"{fake}:/usr/bin:/bin:/usr/sbin:/sbin", "TERM": "dumb"},
    )
    assert uninstall.returncode == 0, uninstall.stderr
    assert f"rm -f {tmp_path}/elsewhere/bin/abstractcode" in uninstall.stdout


@pytest.mark.skipif(__import__("shutil").which("pwsh") is None, reason="needs PowerShell 7 (pwsh)")
def test_install_ps1_builds_the_code_cli_and_exposes_the_commands_by_default(tmp_path: Path) -> None:
    script = ROOT / "scripts" / "install.ps1"
    env = {**os.environ, "HOME": str(tmp_path), "USERPROFILE": str(tmp_path), "LOCALAPPDATA": str(tmp_path / "lad"),
           "PROCESSOR_ARCHITECTURE": "AMD64"}
    for key in [k for k in env if k.upper().endswith(("_KEY", "_TOKEN"))]:
        del env[key]
    fake = tmp_path / "fakebin"
    fake.mkdir()
    _fake_cargo(fake)
    env["PATH"] = f"{fake}{os.pathsep}{env['PATH']}"
    argv = ["pwsh", "-NoProfile", "-File", str(script), "-Print", "-Profile", "light", "-Port", "18999"]
    out = subprocess.run(argv, check=True, capture_output=True, text=True, env=env).stdout
    assert re.search(r"cargo install --locked --force --root \S*\.local abstractcode --version ", out)
    assert re.search(r"cargo install --locked --force --root \S*\.local abstractgateway-console --version ", out)
    assert f" {_CLI_FROM} " in _install_line(out)
    assert "AbstractCode (terminal)" not in out  # the plain block is for a real install
    # The command is `abstractcode` when it is on PATH, else `& '<cargo bin>/abstractcode'`.
    assert re.search(r"^  Code: +(abstractcode|& '[^']*abstractcode')   \(sign in once: \S.* login --token <admin token: Get-Content ", out, flags=re.M)
    block = _printed_block(out, "Commands (in ")
    assert [line.split()[0] for line in block][:2] == ["abstractgateway", "abstractgateway-config"]
    opt_out = subprocess.run(argv + ["-NoCodeCli", "-NoCoreCli"], check=True, capture_output=True, text=True, env=env).stdout
    assert "abstractcode --version" not in opt_out and "--with-executables-from" not in _install_line(opt_out)
    assert "Code:       not installed (skipped with -NoCodeCli)" in opt_out
    alias = subprocess.run(argv + ["-WithCodeCli", "-WithCoreCli"], check=True, capture_output=True, text=True, env=env).stdout
    assert "abstractcode --version" in alias and f" {_CLI_FROM} " in _install_line(alias)


def test_bootstrap_flags_list_the_cli_opt_outs() -> None:
    from abstractframework.install_manifest import BOOTSTRAP_FLAGS

    flags = {f["sh"]: f["ps"] for f in BOOTSTRAP_FLAGS}
    assert flags["--no-code-cli"] == "-NoCodeCli" and flags["--no-core-cli"] == "-NoCoreCli"
    assert "--with-code-cli" not in flags and "--with-core-cli" not in flags
    sh = (ROOT / "scripts" / "install.sh").read_text(encoding="utf-8")
    install_md = (ROOT / "docs" / "install.md").read_text(encoding="utf-8")
    for sh_flag, ps_flag in flags.items():
        assert f"#   {sh_flag.split()[0]}" in sh, f"install.sh --help lists {sh_flag}"
    for sh_flag, ps_flag in (("--no-code-cli", "-NoCodeCli"), ("--no-core-cli", "-NoCoreCli")):
        assert f"| `{sh_flag}` | `{ps_flag}` |" in install_md


def test_install_sh_app_hints_use_the_gateway_launch_flag(tmp_path: Path) -> None:
    from abstractframework import NPM_RELEASE_VERSIONS

    proc = _install_sh_print(tmp_path, "--with-apps", "--no-console", "--no-tray", profile="light")
    assert proc.returncode == 0, proc.stderr
    out = proc.stdout
    base = "http://127.0.0.1:18999"
    # Launch flags, never an environment variable, carry the gateway address.
    assert "ABSTRACTGATEWAY_URL" not in out
    # The apps open through the gateway (/apps/<app>/); npx is the advanced, standalone way.
    assert f"the browser apps open through the gateway: in the console's Apps page, Install, then Open (each at {base}/apps/<app>/)" in out
    hints = _printed_block(out, "advanced: run one on its own, outside the gateway")
    # Every released app takes the gateway address as a launch flag.
    assert hints == [f"npx -y {pkg}@{v} --gateway-url {base}" for pkg, v in NPM_RELEASE_VERSIONS.items()]
    assert "sign-in screen" not in out
    assert f"Apps:       {base}/apps/<app>/   (console > Apps > Open; <app>: observer, code, flow, continuum, entity)" in out
    assert f"Standalone: npx -y @abstractframework/flow --gateway-url {base}   (advanced;" in out


def test_install_ps1_carries_the_same_lists_as_install_sh() -> None:
    sh = (ROOT / "scripts" / "install.sh").read_text(encoding="utf-8")
    ps1 = (ROOT / "scripts" / "install.ps1").read_text(encoding="utf-8")
    sh_extras = re.search(r'^AF_COMPILED_EXTRAS="([^"]+)"$', sh, flags=re.M)
    ps_extras = re.search(r"^\$AfCompiledExtras = @\((.*)\)$", ps1, flags=re.M)
    assert sh_extras and ps_extras
    assert sh_extras.group(1).split() == _COMPILED_EXTRAS
    # install.ps1 (Python 3.12 on Windows) takes echo cancellation from its cp311-cp313 Windows wheel
    # (root backlog 0988); install.sh keeps it compiled-only (no macOS/Linux wheels).
    assert re.findall(r"'([^']+)'", ps_extras.group(1)) == _PS1_COMPILED_EXTRAS
    assert "GATEWAY_FLAG_APPS" not in sh and "GatewayFlagApps" not in ps1
    assert "ABSTRACTGATEWAY_URL" not in sh and "ABSTRACTGATEWAY_URL" not in ps1
    assert 'AF_WITH_WHEELS="webrtcvad-wheels>=2.0.14"' in sh
    assert "$AfWithWheels = 'webrtcvad-wheels>=2.0.14'" in ps1
    for line in _ALWAYS:
        assert f'echo "{line}"' in sh
        assert f'"{line}"' in ps1
    assert f"AF_SKIPPED_LINE=\"{_SKIPPED.format(flag='--full')}\"" in sh
    assert f"$AfSkippedLine = '{_PS1_SKIPPED.format(flag='-Full')}'" in ps1
    assert f"$AfGgufSkipped = '{_GGUF_SKIPPED.format(flag='-Full')}'" in ps1
    assert f'AF_LLAMA_INDEX="{_LLAMA}"' in sh and f"$AfLlamaIndex = '{_LLAMA}'" in ps1
    sh_cpu = re.search(r'^AF_LLAMA_CPU_PIN="([^"]+)"$', sh, flags=re.M)
    ps_cpu = re.search(r"^\$AfLlamaCpuPin = '([^']+)'$", ps1, flags=re.M)
    assert sh_cpu and ps_cpu and sh_cpu.group(1) == ps_cpu.group(1)
    # relative names + Push-Location: uv splits --overrides/--constraints values at whitespace
    assert "'--constraints', 'uv-constraints.txt'" in ps1 and "@('--overrides', 'uv-overrides.txt')" in ps1
    assert "Push-Location -LiteralPath $DataDir" in ps1
    assert "if (Install-GatewayVoice $true -Soft) {" in ps1 and "Write-Warn2 $AfGgufSkipped" in ps1


@pytest.mark.skipif(__import__("shutil").which("pwsh") is None, reason="needs PowerShell 7 (pwsh)")
def test_install_ps1_parses_and_prints_the_prebuilt_wheel_install_command(tmp_path: Path) -> None:
    script = ROOT / "scripts" / "install.ps1"
    parse = subprocess.run(
        [
            "pwsh", "-NoProfile", "-Command",
            "$e=$null; $t=$null; [System.Management.Automation.Language.Parser]::ParseFile("
            f"'{script}', [ref]$t, [ref]$e) | Out-Null; $e.Count",
        ],
        check=True, capture_output=True, text=True,
    ).stdout.strip()
    assert parse == "0"
    env = {**os.environ, "HOME": str(tmp_path), "USERPROFILE": str(tmp_path), "LOCALAPPDATA": str(tmp_path / "lad"),
           "PROCESSOR_ARCHITECTURE": "AMD64"}
    # PATH without nvidia-smi: the gpu profile's CPU stack (PyPI torch; llama.cpp vulkan, then cpu).
    # The CUDA stacks are covered with a fake nvidia-smi in tests/test_install_ps1_gpu_stack.py.
    env["PATH"] = os.pathsep.join([os.path.dirname(__import__("shutil").which("pwsh")), "/usr/bin", "/bin"])
    argv = ["pwsh", "-NoProfile", "-File", str(script), "-Print", "-Profile", "gpu", "-Port", "18999"]
    out = subprocess.run(argv, check=True, capture_output=True, text=True, env=env).stdout
    assert _printed_overrides(out) == _PS1_DEFAULT_OVERRIDES
    assert _printed_block(out, "uv-constraints.txt:") == [*_release_matrix(), "llama-cpp-python==0.3.36"]
    install = _install_line(out)
    assert "--with 'webrtcvad-wheels>=2.0.14'" in install
    assert (
        f"--with '{_voice_req()}' --with llama-cpp-python==0.3.36 --constraints uv-constraints.txt "
        f"--find-links {_LLAMA}/vulkan/llama-cpp-python/ --overrides uv-overrides.txt "
    ) in install
    assert " ".join(f"--no-build-package {p}" for p in _PS1_NO_BUILD) in install
    assert _PS1_SKIPPED.format(flag="-Full") in out
    assert f"GGUF:       llama-cpp-python 0.3.36 (vulkan wheel from {_LLAMA}/vulkan/llama-cpp-python/)" in out
    assert not (tmp_path / "lad").exists(), "-Print must not write anything"
    if __import__("shutil").which("cl.exe") is None:
        full = subprocess.run(argv + ["-Full"], capture_output=True, text=True, env=env)
        assert full.returncode != 0 and " tool install " not in full.stdout


def _serve(routes: dict[str, object]):
    import http.server
    import threading

    class Handler(http.server.BaseHTTPRequestHandler):
        def do_GET(self) -> None:  # noqa: N802
            body = routes.get(self.path)
            if body is None:
                self.send_response(404)
                self.end_headers()
                return
            data = json.dumps(body).encode()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_POST(self) -> None:  # noqa: N802 - the doctor must never mutate
            raise AssertionError("doctor sent a POST")

        def log_message(self, *args: object) -> None:
            return

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


def test_doctor_probes_gateway_and_engines_read_only(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from abstractframework.cli import build_doctor_report, main

    server = _serve(
        {
            "/api/health": {"status": "healthy", "service": "abstractgateway"},
            "/api/version": {"version": "0.34.3"},
            "/v1/models": {"data": [{"id": "qwen3-8b"}, {"id": "gemma"}]},
        }
    )
    base = f"http://127.0.0.1:{server.server_address[1]}"
    fake_bin = tmp_path / "bin"
    fake_bin.mkdir()
    cfg = fake_bin / "abstractgateway-config"
    cfg.write_text(
        "#!/bin/sh\n"
        'echo \'{"gateway": {"data_dir": "/data/gw", "auth_configured": true, '
        '"store_backend": "file"}, "service": {"installed": true}}\'\n'
    )
    cfg.chmod(0o755)
    monkeypatch.setenv("PATH", f"{fake_bin}{os.pathsep}{os.environ.get('PATH', '')}")
    monkeypatch.setenv("ABSTRACTGATEWAY_URL", base)
    monkeypatch.setenv("OLLAMA_BASE_URL", base)
    monkeypatch.setenv("LMSTUDIO_BASE_URL", f"{base}/v1")
    try:
        report = build_doctor_report(include_environment=True, include_network=True, timeout=2)
    finally:
        server.shutdown()

    checks = {check["id"]: check for check in report["checks"]}  # type: ignore[index]
    assert report["schema"] == "abstractframework_doctor_v2"
    assert {"os", "arch", "python"} <= set(report["platform"])  # type: ignore[arg-type]
    assert checks["gateway"]["status"] == "ok"
    assert checks["gateway"]["data"]["url"] == base
    assert checks["gateway:config"]["data"]["data_dir"] == "/data/gw"
    assert checks["gateway:config"]["data"]["service"] == {"installed": True}
    assert checks["engine:ollama"]["status"] == "ok"
    assert checks["engine:ollama"]["data"]["version"] == "0.34.3"
    assert checks["engine:lmstudio"]["data"]["models"] == 2
    for key in ("python", "uv", "node", "disk", "profile:apple", "profile:gpu"):
        assert key in checks
    assert {check["status"] for check in report["checks"]} <= {"ok", "warn", "error", "info"}  # type: ignore[union-attr]

    assert main(["doctor", "--json", "--no-network"]) in (0, 1)


def test_doctor_reports_unreachable_gateway_as_warning(monkeypatch: pytest.MonkeyPatch) -> None:
    import socket

    from abstractframework.cli import build_doctor_report

    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()  # nothing listens here now
    monkeypatch.setenv("ABSTRACTGATEWAY_URL", f"http://127.0.0.1:{port}")
    monkeypatch.setenv("OLLAMA_BASE_URL", f"http://127.0.0.1:{port}")
    monkeypatch.setenv("LMSTUDIO_BASE_URL", f"http://127.0.0.1:{port}")
    monkeypatch.setenv("PATH", "/nonexistent")
    report = build_doctor_report(include_environment=False, include_network=True, timeout=1)
    checks = {check["id"]: check for check in report["checks"]}  # type: ignore[index]
    assert checks["gateway"]["status"] == "warn"
    assert checks["engine:ollama"]["status"] == "info"
    assert checks["engine:lmstudio"]["status"] == "info"
    assert checks["gateway:config"]["status"] == "info"


def test_install_sh_installs_local_voice_on_every_profile(tmp_path: Path) -> None:
    """Supertonic TTS + Whisper STT run on CPU and ship wheels everywhere the installer runs."""
    for profile in ("light", _host()[0]):
        sub = tmp_path / profile
        sub.mkdir()
        proc = _install_sh_print(sub, "--no-tray", "--no-console", profile=profile, compiler=True)
        assert proc.returncode == 0, proc.stderr
        assert f"--with '{_voice_req()}' " in _install_line(proc.stdout)
        assert "Voice:      Supertonic (text-to-speech) and Whisper (speech-to-text), local on CPU" in proc.stdout


def test_install_ps1_installs_local_voice_supertonic_only_on_arm64() -> None:
    ps1 = (ROOT / "scripts" / "install.ps1").read_text(encoding="utf-8")
    assert "$AfWithVoice = 'abstractvoice[supertonic,stt]'" in ps1
    assert "$AfWithVoiceArm64 = 'abstractvoice[supertonic]'" in ps1
    assert "if ($voice.Spec) { $argv += @('--with', (Get-VoiceRequirement $voice.Spec $isRelease)) }" in ps1
    # Voice never fails an install: one retry without it, then the normal install.
    assert "function Install-GatewayVoice" in ps1
    assert "Install-Gateway $Gguf -Soft) { $voice.Result = $voice.Ok; return $true }" in ps1


def test_install_sh_retries_without_voice_when_its_wheels_are_missing(tmp_path: Path) -> None:
    """Voice never fails an install (e.g. glibc older than 2.28 has no onnxruntime wheel): a fake uv
    that refuses abstractvoice must end in a working install that keeps llama.cpp and says voice
    was skipped."""
    fake = _fake_bin(tmp_path, compiler=False)
    tool_bin = tmp_path / "toolbin"
    calls = tmp_path / "uv-calls.log"
    uv = fake / "uv"
    uv.write_text(
        "#!/bin/sh\n"
        f'echo "$*" >> "{calls}"\n'
        'case "$1 $2" in\n'
        '  "--version "*) echo "uv 0.0.0" ;;\n'
        f'  "tool dir") echo "{tool_bin}" ;;\n'
        '  "tool install")\n'
        '    for a in "$@"; do case "$a" in \'abstractvoice[\'*) echo "simulated: no onnxruntime wheel" >&2; exit 2 ;; esac; done\n'
        f'    mkdir -p "{tool_bin}" && printf "#!/bin/sh\\nexit 0\\n" > "{tool_bin}/abstractgateway" && chmod +x "{tool_bin}/abstractgateway" ;;\n'
        "esac\n"
        "exit 0\n"
    )
    uv.chmod(0o755)
    proc = subprocess.run(
        ["sh", str(ROOT / "scripts" / "install.sh"), "--profile", "light", "--port", "18997",
         "--no-start", "--no-service", "--no-open", "--no-modify-path", "--no-console"],
        capture_output=True, text=True,
        env={"HOME": str(tmp_path), "PATH": f"{fake}:/usr/bin:/bin:/usr/sbin:/sbin", "TERM": "dumb",
             "XDG_DATA_HOME": str(tmp_path / "data")},
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr
    installs = [line for line in calls.read_text().splitlines() if line.startswith("tool install ")]
    assert len(installs) == 2
    assert "abstractvoice[supertonic,stt]" in installs[0] and "abstractvoice[" not in installs[1]
    if _host()[1]:  # this machine has a llama.cpp wheel: the retry keeps it
        assert "--find-links" in installs[1]
        assert "GGUF:       llama-cpp-python " in proc.stdout
    assert "Voice:      skipped: its packages did not install on this system" in proc.stdout
    assert "local voice (Supertonic, Whisper) did not install on this system: retrying without it" in proc.stdout


def test_install_sh_ask_wait_is_a_validated_flag(tmp_path: Path) -> None:
    for flag in ("--ask-wait", "--console-wait"):  # --console-wait: the earlier name, an alias
        home = tmp_path / flag.strip("-")
        home.mkdir()
        proc = _install_sh_print(home, "--no-tray", flag, "abc", profile="light", compiler=True)
        assert proc.returncode != 0
        assert "--ask-wait must be a number of seconds (got 'abc')" in proc.stderr
    sh = (ROOT / "scripts" / "install.sh").read_text(encoding="utf-8")
    assert "AF_ASK_WAIT" not in sh and "AF_CONSOLE_WAIT" not in sh  # a launch flag, never an environment variable


# --- install.ps1: re-running the line upgrades in place (same contract as install.sh [17]) ------------


def _ps1_print(tmp_path: Path, *extra: str, path_prefix: Path | None = None) -> str:
    env = {**os.environ, "HOME": str(tmp_path), "USERPROFILE": str(tmp_path), "LOCALAPPDATA": str(tmp_path / "lad"),
           "PROCESSOR_ARCHITECTURE": "AMD64"}
    if path_prefix is not None:
        env["PATH"] = f"{path_prefix}{os.pathsep}{env.get('PATH', '')}"
    for key in [k for k in env if k.upper().endswith(("_KEY", "_TOKEN"))]:
        del env[key]
    argv = ["pwsh", "-NoProfile", "-File", str(ROOT / "scripts" / "install.ps1"), "-Print", "-Profile", "light", "-Port", "18999", *extra]
    return subprocess.run(argv, check=True, capture_output=True, text=True, env=env).stdout


def _framework_version() -> str:
    return json.loads((ROOT / "docs" / "installers" / "install-manifest.json").read_text(encoding="utf-8"))["framework"]["version"]


@pytest.mark.skipif(__import__("shutil").which("pwsh") is None, reason="needs PowerShell 7 (pwsh)")
def test_install_ps1_rerun_says_what_it_finds_and_keeps_the_choices(tmp_path: Path) -> None:
    fw = _framework_version()
    assert f"No AbstractFramework install found: installing AbstractFramework {fw}" in _ps1_print(tmp_path / "first")
    data = tmp_path / "lad" / "AbstractGateway"
    data.mkdir(parents=True)
    (data / "bootstrap.env").write_text("PORT=18999\nMODE=background\nPROFILE=light\nFRAMEWORK_VERSION=0.6.0\nCONSOLE=0\nCORE_CLI=0\nTRAY=0\n")
    out = _ps1_print(tmp_path)
    assert f"AbstractFramework 0.6.0 found: upgrading to AbstractFramework {fw}" in out
    assert "kept from the previous install: -NoConsole, -NoCoreCli, -NoTray" in out
    install = _install_line(out)
    assert "--with-executables-from" not in install
    assert re.search(r" '?abstractgateway==[0-9.]+'?$", install.rstrip()), install  # no [tray]
    assert "Terminal console (" not in out
    back = _ps1_print(tmp_path, "-WithCoreCli", "-WithTray")
    assert f" {_CLI_FROM} " in _install_line(back) and "abstractgateway[tray]==" in _install_line(back)
    (data / "bootstrap.env").write_text(f"PORT=18999\nMODE=background\nPROFILE=light\nFRAMEWORK_VERSION={fw}\n")
    assert f"AbstractFramework {fw} found: already up to date" in _ps1_print(tmp_path)


@pytest.mark.skipif(__import__("shutil").which("pwsh") is None, reason="needs PowerShell 7 (pwsh)")
def test_install_ps1_keeps_a_custom_data_dir_through_the_pointer(tmp_path: Path) -> None:
    custom = tmp_path / "gwdata"
    custom.mkdir()
    (custom / "bootstrap.env").write_text("PORT=18999\nMODE=background\nPROFILE=light\n")
    (tmp_path / ".abstractframework").mkdir()
    (tmp_path / ".abstractframework" / "gateway.json").write_text(json.dumps({"data_dir": str(custom), "port": 18999, "schema": 1}))
    out = _ps1_print(tmp_path)
    assert f"kept from the previous install: -DataDir {custom}" in out
    assert f"Data dir:   {custom}" in out


@pytest.mark.skipif(__import__("shutil").which("pwsh") is None, reason="needs PowerShell 7 (pwsh)")
def test_install_ps1_pin_latest_has_no_release_matrix(tmp_path: Path) -> None:
    out = _ps1_print(tmp_path, "-Pin", "latest")
    assert "installing the newest abstractgateway (-Pin latest)" in out
    assert _printed_block(out, "uv-constraints.txt:") == ["llama-cpp-python==0.3.36"]


def _pre_062_install(tmp_path: Path, *, everything: bool, gateway: str = "0.7.1") -> Path:
    """A 0.6.1-era install (gateway 0.7.1, the first installer with -NoCodeCli/-NoCoreCli) for
    install.ps1 -Print: bootstrap.env without the choices, a gateway uv tool (a fake uv answers
    `tool list`/`tool dir`), its receipt, uv-overrides.txt and, with everything=True, the terminal
    console and abstractcode next to the gateway's commands. GATEWAY: an older install's version."""
    tools, bin_ = tmp_path / "tools", tmp_path / ".local" / "bin"
    (tools / "abstractgateway").mkdir(parents=True)
    bin_.mkdir(parents=True)
    fake = tmp_path / "fakeuv"
    fake.mkdir()
    uv = fake / "uv"
    uv.write_text("#!/bin/sh\ncase \"$1 $2\" in\n  \"--version \"*) echo 'uv 0.0.0' ;;\n  \"tool list\") echo 'abstractgateway v0.7.0' ;;\n"
                  f"  \"tool dir\") if [ \"$3\" = --bin ]; then echo '{bin_}'; else echo '{tools}'; fi ;;\nesac\nexit 0\n")
    uv.write_text(uv.read_text().replace("abstractgateway v0.7.0", f"abstractgateway v{gateway}"))
    uv.chmod(0o755)
    data = tmp_path / "lad" / "AbstractGateway"
    data.mkdir(parents=True)
    spec = f"abstractgateway[tray]=={gateway}" if everything else f"abstractgateway=={gateway}"
    (data / "bootstrap.env").write_text(f"PORT=18999\nMODE=background\nPROFILE=light\nGATEWAY_SPEC={spec}\nGATEWAY_VERSION={gateway}\n")
    extras = ', extras = ["tray"]' if everything else ""
    core = '    { name = "abstractcore", install-path = "/x/abstractcore", from = "abstractcore" },\n' if everything else ""
    (tools / "abstractgateway" / "uv-receipt.toml").write_text(
        f'[tool]\nrequirements = [{{ name = "abstractgateway"{extras}, specifier = "=={gateway}" }}]\nentrypoints = [\n'
        f'    {{ name = "abstractgateway", install-path = "/x/abstractgateway", from = "abstractgateway" }},\n{core}]\n')
    never = "" if everything else "stable-diffusion-cpp-python; sys_platform == 'never'\naec-audio-processing; sys_platform == 'never'\n"
    (data / "uv-overrides.txt").write_text("webrtcvad; sys_platform == 'never'\n" + never)
    if everything:
        (fake / "cl.exe").write_text("#!/bin/sh\nexit 0\n")  # -Full needs a C compiler
        (fake / "cl.exe").chmod(0o755)
        for name in ("abstractgateway-console", "abstractcode"):
            (bin_ / name).write_text(f"#!/bin/sh\necho '{name} 0.0.1'\n")
            (bin_ / name).chmod(0o755)
    return fake


@pytest.mark.skipif(__import__("shutil").which("pwsh") is None, reason="needs PowerShell 7 (pwsh)")
def test_install_ps1_first_upgrade_from_before_0_6_2_reads_the_choices_from_disk(tmp_path: Path) -> None:
    """Same rule as install.sh [19]: the choices a 0.6.1-era bootstrap.env does not record are read
    from disk, so the first upgrade neither adds what was left out nor drops -Full."""
    lean = _ps1_print(tmp_path / "lean", path_prefix=_pre_062_install(tmp_path / "lean", everything=False))
    assert ("the previous install recorded no options (before AbstractFramework 0.6.2): read from disk: terminal console "
            "absent, abstractcode absent, library commands not exposed, tray extra not installed, compiled extras not built") in lean
    install = _install_line(lean)
    assert "--with-executables-from" not in install and "[tray]" not in install, install
    assert "Terminal console (" not in lean
    full = _ps1_print(tmp_path / "full", path_prefix=_pre_062_install(tmp_path / "full", everything=True))
    assert ("read from disk: terminal console present, abstractcode present, library commands exposed, tray extra "
            "installed, compiled extras built (-Full)") in full
    install = _install_line(full)
    assert f" {_CLI_FROM} " in install and "abstractgateway[tray]==" in install, install
    assert "--with llama-cpp-python " in install and "llama-cpp-python==" not in install, install


@pytest.mark.skipif(__import__("shutil").which("pwsh") is None, reason="needs PowerShell 7 (pwsh)")
def test_install_ps1_an_option_that_did_not_exist_yet_takes_todays_default(tmp_path: Path) -> None:
    """Upgrade safety D-C (same rule as install.sh [19c]): a gateway 0.5.0 install (AbstractFramework
    0.4.0) had no -NoCoreCli, -NoCodeCli or -NoConsole, so their absence on disk is the old default:
    the first upgrade exposes the library commands and builds the console and abstractcode."""
    out = _ps1_print(tmp_path, path_prefix=_pre_062_install(tmp_path, everything=False, gateway="0.5.0"))
    older = "(no such option before gateway 0.5.0's installer: today's default, on)"
    assert f"terminal console absent {older}, abstractcode absent {older}, library commands not exposed {older}" in out, out
    assert f" {_CLI_FROM} " in _install_line(out)
    assert "Terminal console (" in out


def _ps1_fake_network_gateway(tmp_path: Path, stored_port: int) -> Path:
    """A previous install for install.ps1: bootstrap.env says port 18095 and the installed gateway's
    Network setting stores STORED_PORT (a fake `abstractgateway network status --json`; `network set`
    is logged, so an overwrite shows)."""
    bin_ = tmp_path / ".local" / "bin"
    bin_.mkdir(parents=True)
    fake = tmp_path / "fakeuv"
    fake.mkdir()
    (fake / "uv").write_text("#!/bin/sh\ncase \"$1 $2\" in\n  \"--version \"*) echo 'uv 0.0.0' ;;\n  \"tool list\") echo 'abstractgateway v0.8.1' ;;\n"
                             f"  \"tool dir\") echo '{bin_}' ;;\nesac\nexit 0\n")
    (fake / "uv").chmod(0o755)
    (bin_ / "abstractgateway").write_text(
        "#!/bin/sh\n"
        f"echo \"$* data=$ABSTRACTGATEWAY_DATA_DIR\" >> '{tmp_path}/gw.log'\n"
        "case \"$1 $2\" in\n"
        f"  \"network status\") printf '{{\\n  \"configured\": {{\\n    \"mode\": \"localhost\",\\n    \"port\": {stored_port},\\n"
        "    \"source\": \"stored\",\\n    \"port_source\": \"stored\"\\n  }\\n}\\n' ;;\n"
        "esac\nexit 0\n")
    (bin_ / "abstractgateway").chmod(0o755)
    data = tmp_path / "lad" / "AbstractGateway"
    data.mkdir(parents=True)
    (data / "bootstrap.env").write_text("PORT=18095\nMODE=background\nPROFILE=light\nFRAMEWORK_VERSION=0.7.1\nCONSOLE=0\nCODE_CLI=0\n"
                                        "CORE_CLI=0\nTRAY=0\nFULL=0\nGATEWAY_VERSION=0.8.1\n")
    return fake


@pytest.mark.skipif(__import__("shutil").which("pwsh") is None, reason="needs PowerShell 7 (pwsh)")
def test_install_ps1_keeps_a_port_stored_in_the_network_setting(tmp_path: Path) -> None:
    """Upgrade safety D-A (same rule as install.sh [10]): without -Port, the Network setting's stored
    port (18094) wins over bootstrap.env's (18095); with -Port the given port is used."""
    env = {**os.environ, "HOME": str(tmp_path), "USERPROFILE": str(tmp_path), "LOCALAPPDATA": str(tmp_path / "lad"),
           "PROCESSOR_ARCHITECTURE": "AMD64", "PATH": f"{_ps1_fake_network_gateway(tmp_path, 18094)}{os.pathsep}{os.environ.get('PATH', '')}"}
    for key in [k for k in env if k.upper().endswith(("_KEY", "_TOKEN"))]:
        del env[key]
    argv = ["pwsh", "-NoProfile", "-File", str(ROOT / "scripts" / "install.ps1"), "-Print", "-Profile", "light"]
    out = subprocess.run(argv, check=True, capture_output=True, text=True, env=env).stdout
    assert "port 18094: kept from the gateway's Network setting (bootstrap.env said 18095" in out, out
    assert "Console:    http://127.0.0.1:18094/console" in out
    assert "18095" not in out.split("bootstrap.env said 18095", 1)[1]
    gwlog = (tmp_path / "gw.log").read_text()
    assert "network status --json" in gwlog and "data=" + str(tmp_path / "lad" / "AbstractGateway") in gwlog, gwlog
    explicit = subprocess.run([*argv, "-Port", "18999"], check=True, capture_output=True, text=True, env=env).stdout
    assert "Console:    http://127.0.0.1:18999/console" in explicit and "kept from the gateway's Network setting" not in explicit


def test_install_ps1_upgrades_like_install_sh() -> None:
    """Static parity (CI runs the pwsh tests above): the same state keys, the stop-before-update
    rule for locked files, the service fallback and the changes summary."""
    ps1 = (ROOT / "scripts" / "install.ps1").read_text(encoding="utf-8")
    for key in ("FRAMEWORK_VERSION=", "CONSOLE=", "CODE_CLI=", "CORE_CLI=", "TRAY=", "FULL="):
        assert f'"{key}' in ps1, key
    assert "Stop-RunningGateway" in ps1 and "$stoppedForUpdate = $true" in ps1
    assert "run\\gateway-serve.json" in ps1
    assert "starting the gateway in the background instead" in ps1 and "Start-BackgroundGateway" in ps1
    assert "found: upgrading to" in ps1 and "already up to date" in ps1 and "'  Changes:'" in ps1
    assert "pip freeze --python $toolVenv" in ps1
    # A 0.6.1-era install's unrecorded choices are read from disk in both installers ([19]).
    assert "recorded no options (before AbstractFramework 0.6.2): read from disk" in ps1
    assert "if ((Test-Path -LiteralPath $stateFile) -and $prevGw) {" in ps1 and 'from = "abstractcore"' in ps1
    # One installer at a time per data dir ([20]): both take the lock before the first change.
    assert "Lock-Install $DataDir" in ps1 and "Unlock-Install" in ps1
    sh_text = (ROOT / "scripts" / "install.sh").read_text(encoding="utf-8")
    assert 'LOCK_DIR="$DATA_DIR/update/install.lock"' in sh_text and "Join-Path (Join-Path $DataDirPath 'update') 'install.lock'" in ps1
    sh = (ROOT / "scripts" / "install.sh").read_text(encoding="utf-8")
    for key in ("FRAMEWORK_VERSION=", "CONSOLE=", "CODE_CLI=", "CORE_CLI=", "TRAY=", "FULL="):
        assert f'echo "{key}' in sh, key


def test_install_ps1_no_start_keeps_the_recorded_port_like_install_sh() -> None:
    """Static parity with test_install_user_path.sh [18]: under -NoStart, a recorded port held by a
    process the installer did not start is kept (never moved to the next free port and recorded),
    and the summary says so. The branch must come before the explicit-port and next-free branches."""
    ps1 = (ROOT / "scripts" / "install.ps1").read_text(encoding="utf-8")
    held = ps1.index("elseif ($NoStart -and $state['PORT'] -and \"$Port\" -eq $state['PORT'])")
    assert held < ps1.index("elseif ($explicitPort) { Stop-Install \"port $Port is already in use")
    assert held < ps1.index("using $p (kept for future runs)")
    assert "$portHeld = $true" in ps1 and "if ($portHeld -and -not $script:DryRun)" in ps1
    assert "The install keeps port ${Port}" in ps1
    sh = (ROOT / "scripts" / "install.sh").read_text(encoding="utf-8")
    held_sh = sh.index('elif [ "$NO_START" = 1 ] && [ -n "$ST_PORT" ] && [ "$PORT" = "$ST_PORT" ]; then')
    assert held_sh < sh.index('using $_p (kept for future runs)')


@pytest.mark.skipif(__import__("shutil").which("pwsh") is None, reason="needs PowerShell 7 (pwsh)")
def test_install_ps1_one_installer_at_a_time(tmp_path: Path) -> None:
    """Same rule as install.sh [20]: Lock-Install refuses while the lock's pid runs (Stop-Install with
    the pid, the lock and what to do), takes over a lock whose pid is gone, and Unlock-Install removes
    only its own lock. The functions are loaded from the script's AST (running it would install)."""
    live = subprocess.Popen(["sleep", "300"])
    try:
        data = tmp_path / "data"
        lock = data / "update" / "install.lock"
        lock.mkdir(parents=True)
        (lock / "pid").write_text(str(live.pid))
        script = str(ROOT / "scripts" / "install.ps1").replace("'", "''")
        probe = f"""
$ast = [System.Management.Automation.Language.Parser]::ParseFile('{script}', [ref]$null, [ref]$null)
$names = @('Stop-Install', 'Write-Info', 'Lock-Install', 'Unlock-Install')
foreach ($f in $ast.FindAll({{ param($n) $n -is [System.Management.Automation.Language.FunctionDefinitionAst] -and $names -contains $n.Name }}, $true)) {{ Invoke-Expression $f.Extent.Text }}
$script:LockHeld = $false
try {{ Lock-Install '{data}'; 'HELD' }} catch {{ "REFUSED: $_" }}
Set-Content -LiteralPath '{lock / "pid"}' -Value '999999'
try {{ Lock-Install '{data}'; "HELD $((Get-Content -Raw '{lock / "pid"}').Trim() -eq "$PID")" }} catch {{ "REFUSED: $_" }}
Unlock-Install
"GONE $(-not (Test-Path '{lock}'))"
"""
        out = subprocess.run(["pwsh", "-NoProfile", "-Command", probe], check=True, capture_output=True, text=True).stdout
    finally:
        live.kill()
    assert f"REFUSED: AFBOOT: another AbstractFramework installer is already running for {data} (pid {live.pid}; lock {lock})" in out, out
    assert "wait until it finishes" in out and "Nothing was changed." in out
    assert "took over a stale installer lock (pid 999999 is no longer running)" in out and "HELD True" in out, out
    assert "GONE True" in out, out


def test_release_profile_names_no_core_extra() -> None:
    """AbstractCore has three install settings (light, apple, gpu); the light profile is plain
    `abstractcore`, so the release profile names no core extra (the old extra names are deprecated
    aliases and must not be advertised)."""
    import abstractframework

    assert abstractframework.CORE_DEFAULT_EXTRAS == []
    assert abstractframework.get_release_profile()["core_extras"] == []


def test_shared_npm_libraries_are_not_launchable_apps() -> None:
    from abstractframework import NPM_LIBRARY_RELEASE_VERSIONS, NPM_RELEASE_VERSIONS, get_release_profile
    from abstractframework.install_manifest import build_install_manifest

    assert not (set(NPM_LIBRARY_RELEASE_VERSIONS) & set(NPM_RELEASE_VERSIONS))
    assert "@abstractframework/note" in NPM_RELEASE_VERSIONS
    manifest = build_install_manifest()
    assert {row["package"]: row["version"] for row in manifest["npm_libraries"]} == NPM_LIBRARY_RELEASE_VERSIONS
    launched = {command[2] for command in manifest["post_install"]["apps"]}
    assert launched == set(NPM_RELEASE_VERSIONS)
    assert get_release_profile()["npm_libraries"] == NPM_LIBRARY_RELEASE_VERSIONS


def test_manifest_app_ids_are_the_gateways_app_ids() -> None:
    """`npm_apps[].id` is what the gateway reads (release pins, `abstractgateway update`) and what
    the installers pass to `abstractgateway apps update`: the gateway's app id. The web Assistant
    is "assistant-web"; "assistant" is the gateway's desktop Assistant (abstractassistant)."""
    from abstractframework.install_manifest import build_install_manifest

    apps = {row["package"]: row["id"] for row in build_install_manifest()["npm_apps"]}
    assert apps["@abstractframework/assistant"] == "assistant-web"
    assert "assistant" not in apps.values()


def test_manifest_app_ids_match_the_sibling_gateway_catalog_when_available() -> None:
    source = ROOT / "abstractgateway" / "src" / "abstractgateway" / "apps_manager.py"
    if not source.exists():
        pytest.skip("The AbstractGateway checkout is not present in this standalone checkout.")
    from abstractframework.install_manifest import build_install_manifest

    catalog = set(re.findall(r'AppSpec\(\s*"([a-z0-9-]+)",\s*"[^"]*",\s*"(@abstractframework/[a-z0-9-]+)"', source.read_text(encoding="utf-8")))
    assert catalog, "no AppSpec rows found in the gateway's apps_manager.py"
    for row in build_install_manifest()["npm_apps"]:
        assert (row["id"], row["package"]) in catalog, (row, sorted(catalog))


def test_release_installer_requests_notes_and_camera_not_only_constraints(tmp_path: Path) -> None:
    result = _install_sh_print(tmp_path, profile="light")
    assert result.returncode == 0, result.stderr
    command = next(line for line in result.stdout.splitlines() if "tool install" in line)
    assert "--with abstractnote" in command
    assert "--with abstractcamera" in command
    assert "--with abstractavatar" in command
    assert "--constraints uv-constraints.txt" in command


@pytest.mark.skipif(__import__("shutil").which("pwsh") is None, reason="needs PowerShell 7 (pwsh)")
def test_windows_release_installer_requests_notes_and_camera(tmp_path: Path) -> None:
    output = _ps1_print(tmp_path)
    command = next(line for line in output.splitlines() if "tool install" in line)
    assert "--with abstractnote" in command
    assert "--with abstractcamera" in command
    assert "--with abstractavatar" in command
